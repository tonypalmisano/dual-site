# Architecture and localization

## One editorial source

Reuse the project's CMS, models and libraries. For a simple new informational site, favor static generation from structured data and localized copy. Render on the server when prices or stock must be current at request time. Avoid a second translation engine.

1. Keep entity and content IDs independent of slugs. Separate shared facts such as duration in minutes, market conditions such as price, currency and availability, and localized copy such as titles, benefits, questions and labels. Track source, actual verification date, validity and owner. Keep internal notes outside distributed data.
2. Select confirmed public fields, apply market rules and translations, then render both views and structured data. Reuse numeric values in answers. Avoid manual copies. Escape for the output context and validate links. Keep private records out of client code.
3. When a source changes, flag affected translations using revisions, hashes or diffs. Update answers, views, indexes, caches and metadata together. A build date cannot establish price freshness. When live data is missing or stale, link to an available verification source. Avoid freezing stock or availability in static pages.
4. Preserve valid URLs, styling, functionality and others' edits on existing sites. For migrations, map old routes to equivalent new pages and avoid redirect chains.

## Two public paths

Example routes for the same ID `workshops.wheel`:

| Locale | Visual page | Agent page |
|---|---|---|
| it | /it/corsi/tornio/ | /it/ai/corsi/tornio/ |
| en | /en/classes/wheel/ | /en/ai/classes/wheel/ |

- Link each visual homepage to its local text index. Give each page a visible descriptive link to its counterpart, such as “Text view for AI agents”. Link each agent page back to the full page and its locale index. Link all entries from that index in HTML. On a single-page site, use an index and anchored sections within one text page. Keep links usable without scripts.
- A subdomain such as `agent.example.org` can suit infrastructure needs. [DNS](https://www.cloudflare.com/learning/dns/what-is-dns/) resolves names. HTTP requests identify resources. Never infer visitor identity from DNS. If Markdown is useful, provide an explicit URL with the correct media type. For negotiated responses test `Accept`, `Vary: Accept`, caching and HTML fallback. Do not vary substantive content by User-Agent. Avoid [cloaking](https://developers.google.com/search/docs/essentials/spam-policies#cloaking).
- Keep visual pages useful to crawlers that ignore the dedicated path. Render essential facts and links in initial HTML. Check robots rules and existing restrictions on every host. Respect owner preferences for search and training. Offer `llms.txt`, Markdown or public JSON for specific consumers when useful. [Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) requires no special AI files.

## What to show

**People.** Design hierarchy and navigation around the primary task. Show offer, audience, authorized evidence, constraints and next action. Use semantic HTML, logical headings, optimized images with useful alternatives, visible focus, contrast and responsive layouts. Include field labels, errors, confirmations and next steps. If a backend is missing, disclose the limitation and use an authorized real channel. Never simulate successful submissions.

**Agents.** Generate lightweight HTML with unique title, entity, language, service area, audience, offer, eligibility, exclusions, prices with units and terms, hours with time zone, contacts and applicable actions. Omit irrelevant fields. Organize facts with headings, lists and term–value pairs. Provide specific questions with self-contained answers, public source links and actual verification dates when available. Avoid video, client dependencies, unnecessary trackers and manipulative instructions. Link to the operational journey. Reading a link must never create an order or booking.

**Maintenance.** Start with real questions and test findings. When a need emerges, update the most relevant answer in both views. Create pages only for distinct value. Avoid near-duplicate location or keyword pages and automatic calendar-driven publishing.

## Languages and discovery

- Use BCP 47 tags and stable URLs. Set `html lang` and correct text direction, including right-to-left scripts. Use native language names in the switcher and preserve entity and view. Avoid forced IP or browser-language redirects.
- Localize copy, slugs according to project conventions, menus, alt text, accessible labels, forms, errors, confirmations, titles, descriptions, social previews and answers. Preserve glossary, plurals, variables and markup. Adapt formats, units and time zones. Translation alone never changes price, currency or market. Flag incomplete variants and omit them from publication links until ready. Never silently substitute primary-language copy.
- On translated canonical pages use reciprocal absolute [hreflang](https://developers.google.com/search/docs/specialty/international/localized-versions) entries including self, only among published equivalents. Choose a consistent HTML, header or sitemap method. Reserve `x-default` for the real fallback where useful. Distinguish supported hreflang values from internal locale codes.
- Distinct visual pages normally use self-referencing [canonicals](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls). For lightweight equivalents with the same main content, point to the visual page in the same language. For substantially distinct indexable resources, use their own canonical and separate hreflang cluster. Include only indexable canonical URLs in sitemaps. Never invent production domains or public URLs for prototypes.
- Where appropriate generate JSON-LD from the same model with evidence-supported Schema.org types, consistent IDs, URLs and language. Verify against visible text. Never invent ratings, reviews, prices, addresses or availability.
