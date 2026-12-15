# Acceptance testing

## Check the build

Run project checks and compare the complete page and locale matrix with the brief. Match IDs and translations against source data. Look for missing keys, untranslated strings, broken placeholders, plural errors, expired content and dead links. Check both the initial HTTP response and the rendered page.

For static HTML or locally saved responses use the bundled checker with Python 3.9+ and no extra packages. If unavailable or formats differ, run equivalent project-native checks. Resolve the script relative to the skill directory. Confirm a summary was printed. On macOS, /usr/bin/python3 may be a working alternative.

```sh
python3 "/path/to/dual-site/scripts/check_views.py" checks.json dist
```

Keep the test manifest outside public output. Derive coverage from the brief and expected values from verified facts independently of rendering. Here is a bilingual example with localized facts:

```json
{
  "locales": ["it", "en"],
  "pages": [
    {
      "id": "wheel",
      "views": {
        "it": {
          "human": "it/tornio/index.html",
          "agent": "it/ai/tornio/index.html",
          "url": "https://example.org/it/tornio/",
          "agentUrl": "https://example.org/it/ai/tornio/",
          "facts": ["90 minuti", "35 €"]
        },
        "en": {
          "human": "en/wheel/index.html",
          "agent": "en/ai/wheel/index.html",
          "url": "https://example.org/en/wheel/",
          "agentUrl": "https://example.org/en/ai/wheel/",
          "facts": ["90 minutes", "€35"]
        }
      }
    }
  ]
}
```

- Cover all locales per ID unless a page-level `locales` list documents a market exception. Use file paths relative to the build root, absolute URLs and at least one shared text fact per pair. For local tests use the configured test origin.
- By default check language, title, h1, reciprocal links, expected text in both views, active scripts and heavy media in agent pages, canonical URLs and HTML hreflang on multilingual visual pages. Set page-level `"agentCanonical": "self"` for independent agent resources with their own hreflang. For headers, sitemaps or previews without SEO use `--skip-seo` and check those signals separately.
- Exit codes are 0 for passed checks, 1 for discrepancies and 2 for input or usage errors. The summary covers the supplied manifest only. The checker matches normalized HTML text and cannot assess CSS, meaning, redirects, accessibility or translation quality. Old and new prices may coexist. Inspect for contradictions and omitted pages separately.

## Test each locale independently

1. **Customer** — Open the homepage on mobile and desktop. Navigate by keyboard, switch language and view on an internal page, find a service, understand pricing and conditions and test the main action in a test environment. Check truncation, direction, focus order, labels and error states. Review sensitive copy manually or flag it for native review.
2. **Agent** — Start from the homepage and follow HTML links without JavaScript. Find the agent page and answer questions in the requested language about eligibility, price or conditions and one unknown fact. Record answers, evidence, URLs, actions and discrepancies. Acknowledging an unknown is correct when evidence is missing. Confirm that people can find the same facts.
3. **Update** — In a test copy change a shared fact, regenerate and verify all affected views including market exceptions. Ensure the old value disappears and stale translations are flagged. Exclude test changes from delivery.
4. **Deployment** — On an authorized server check HTTP status, content type, caching, links, robots rules, sitemap, canonical URLs, hreflang and structured data. Compare transferred bytes and requests under repeatable conditions. Distinguish local and production evidence.

Report expected and verified pairs per locale, issues, skipped tests and reasons in the user's language. If asked to track AI visibility over time, fix a question set per market and record dates, product, model and known conditions. Count accurate mentions separately from linked citations over valid trials. Separate execution errors and abstentions. Avoid causal claims from before-and-after comparisons.

## Anti-cloaking

For every locale sample a representative pair for each page template and routing rule, including commercial journeys. On an authorized server:

1. Repeat anonymous requests for each URL with browser and test crawler User-Agent values. Hold language, requested format, absence of cookies and network conditions constant. Record status, redirect chain, destination, main text and action links. Repeat in reverse order to detect cache effects.
2. Compare responses and visible rendered content at the same URL. Then compare prices, terms, availability and actions across views. Different layouts and faithful summaries are fine. Flag material bot-only content, text hidden to manipulate search and misleading redirects. Distinguish access controls and abuse prevention from editorial manipulation.
3. Where accessible, inspect traffic-specific server, middleware, CDN and cache rules. Changing User-Agent cannot simulate a verified crawler. Report sample, differences and limitations. With static files only, mark server behavior as unverified. Never pass the check with unexplained material discrepancies.
