"""Check rendered HTML pairs against an independent local acceptance manifest."""
import argparse
import json
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urldefrag


def normalize(value):
    return " ".join(unicodedata.normalize("NFC", value).casefold().split())


class Page(HTMLParser):
    void = set("area base br col embed hr img input link meta param source track wbr".split())

    def __init__(self, path, url):
        super().__init__()
        self.base, self.lang = url, ""
        self.stack, self.body, self.title, self.heading = [], [], [], []
        self.canon, self.alts, self.links, self.heavy = [], {}, set(), set()
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang", "")
        href = a.get("href", "").strip()
        if tag == "base" and href:
            self.base = urljoin(self.base, href)
        if tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canon.append(href)
            if "alternate" in rel and a.get("hreflang"):
                self.alts.setdefault(a["hreflang"].lower(), []).append(href)
        if tag in {"video", "audio", "iframe", "embed", "object"} or (
            tag == "script" and ("src" in a or a.get("type", "").lower()
                                 not in {"application/ld+json", "application/json"})
        ):
            self.heavy.add(tag)
        hidden = (self.stack and self.stack[-1][1]) or "hidden" in a or tag in {
            "script", "style", "template", "noscript"
        }
        if tag == "a" and href and not hidden:
            self.links.add(urldefrag(urljoin(self.base, href))[0])
        if tag not in self.void:
            self.stack.append((tag, bool(hidden)))

    def handle_endtag(self, tag):
        for i in reversed(range(len(self.stack))):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if not self.stack or self.stack[-1][1]:
            return
        tags = {t for t, _ in self.stack}
        if "title" in tags and "head" in tags:
            self.title.append(data)
        if "body" in tags:
            self.body.append(data)
            if "h1" in tags:
                self.heading.append(data)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def strings(values, label):
    require(isinstance(values, list) and values and
            all(isinstance(s, str) and s.strip() for s in values), label)
    return values


def locales(values):
    result = strings(values, "missing or empty locale list")
    require(len({x.lower() for x in result}) == len(result), "duplicate locales")
    return set(result)


def read_page(root, name, url):
    path = (root / name).resolve(strict=True)
    require(not Path(name).is_absolute() and root in path.parents and path.is_file(),
            f"invalid path {name}")
    return Page(path, url)


def run(args):
    config = json.loads(args.manifest.read_text(encoding="utf-8"))
    root = args.root.resolve(strict=True)
    languages = locales(config["locales"])
    pages = config["pages"]
    require(isinstance(pages, list) and pages, "no pages")
    seen_ids, seen_urls, covered = set(), set(), set()
    errors = []
    count = 0
    for item in pages:
        key, views = item["id"], item["views"]
        require(isinstance(key, str) and key.strip() and key not in seen_ids,
                f"empty or duplicate ID {key}")
        seen_ids.add(key)
        expected = locales(item["locales"]) if "locales" in item else languages
        require(expected <= languages and set(views) == expected,
                f"{key} expected locales {sorted(expected)}, found {sorted(views)}")
        covered.update(expected)
        mode = item.get("agentCanonical", "human")
        require(mode in ("self", "human"), f"{key} invalid agentCanonical")
        for lang, spec in views.items():
            facts = strings(spec["facts"], f"{key} {lang} missing facts")
            count += 1
            for role, field, target in [("human", "url", "agentUrl"), ("agent", "agentUrl", "url")]:
                url = spec[field]
                parts = urlsplit(url)
                require(parts.scheme in ("http", "https") and parts.hostname and
                        "#" not in url and not re.search(r"\s", url) and url not in seen_urls,
                        f"relative, duplicate or invalid URL {url}")
                seen_urls.add(url)
                doc = read_page(root, spec[role], url)

                def check(ok, message):
                    if not ok:
                        errors.append(f"{key} [{lang}/{role}] {message}")

                check(doc.lang.lower() == lang.lower(), f"incorrect lang ({doc.lang})")
                check(normalize(" ".join(doc.title)), "missing title")
                check(normalize(" ".join(doc.heading)), "missing h1")
                check(spec[target] in doc.links, f"missing link to {spec[target]}")
                body = normalize(" ".join(doc.body))
                for fact in facts:
                    pattern = r"(?<!\w)" + re.escape(normalize(fact)) + r"(?!\w)"
                    check(re.search(pattern, body), f"missing expected text {fact!r}")
                if role == "agent":
                    check(not doc.heavy, f"active scripts or heavy media {sorted(doc.heavy)}")
                if args.skip_seo:
                    continue
                own = role == "human" or mode == "self"
                check(doc.canon == [url if own else spec["url"]], "incorrect or missing canonical")
                if own and len(views) > 1:
                    expected_alts = {loc.lower(): [v[field]] for loc, v in views.items()}
                    actual = {k: v for k, v in doc.alts.items() if k != "x-default"}
                    check(actual == expected_alts, "incomplete or inconsistent hreflang")
    require(covered == languages, f"locales without pages {sorted(languages - covered)}")
    for error in errors:
        print(error, file=sys.stderr)
    print(f"{count} pairs, {len(covered)} locales, {len(errors)} errors"
          + (" (SEO skipped)" if args.skip_seo else ""))
    return int(bool(errors))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("root", type=Path)
    parser.add_argument("--skip-seo", action="store_true")
    try:
        sys.exit(run(parser.parse_args()))
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as error:
        parser.error(str(error))
