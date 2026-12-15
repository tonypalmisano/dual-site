# Project discovery and continuity

## Choose a workflow

Read local instructions and the request. Identify the relevant site in the workspace. If several fit and nothing distinguishes them, ask which to use. With a bare command, inspect the project and propose a workflow. Finding editable code does not expand an audit or planning request.

- **New site** — Use client materials and interview for missing information. A starter theme does not establish business facts.
- **Work in progress** — Prefill from current code, including local edits. Distinguish real content, drafts, examples and unlinked routes. Complete both views within the requested scope.
- **Existing site** — Compare available pages with accessible sources. Preserve URLs, design and behavior. Add missing views. With only public access, explain what you inferred and what integration access is missing.
- **Paired views already present** — Repeat discovery on invocation. Compare content, translations and stored decisions against the current state. Use a diff when the prior revision is known, otherwise check the full map. Regenerate and verify affected content and dependencies. Do not automatically install monitors or hooks.

## Gather evidence before asking

1. Inspect relevant documentation, manifests, routes, locale configuration, components in use, pages, catalogs, translation files and accessible public CMS data. Check home, services, pricing, FAQs, contacts, forms, selectors, metadata and structured data. Compare rendered pages where possible. Avoid secrets, private contacts, logs and customer records.
2. Record each relevant field with value, precise source (path and key or URL), status and scope. Separate user statements, observations, inferences, omissions and conflicts. Honor user corrections. When code differs from production, describe development and live states separately.
3. Summarize the findings briefly. Ask only questions that affect the assignment. Exclude fixtures, inherited theme copy and skill examples from business evidence.

## Three distinct decisions

**Languages.** Cross-check enabled routes or CMS locales, reachable pages, actual translations and the language selector. Inspect defaults and fallback behavior. A standalone catalog, disabled locale or fallback copy does not establish an active translation. Report partial locales and missing pages separately. Distinguish source language, primary language and regional variants.

- With no usable language, ask for desired languages and the primary one. With one active language, name it and ask whether to retain it alone or add others.
- With several, list them and ask which others to add, if any. Clarify the primary language only when ambiguous. Never ask for the entire list again or remove locales by omission.
- Add only languages explicitly selected. “Keep current languages” or “add French” settles the question. General technical delegation leaves new languages to the user. Silence authorizes no additions. Continue with active languages. Carry answers forward within the same assignment and revisit additions for a new brief.

**Commercial audience.** Infer segments, roles, geography and needs from the offer, copy, real case studies and purchasing paths. Cite the strongest evidence. Present inferences for confirmation, enrichment or replacement. Ask who the audience is when there is no evidence. Keep segment-dependent content provisional until resolved. Use an audience supplied by the user directly. Carry corrections into offers, messaging, questions and user journeys across both views.

**Strategic goals.** Prefer explicit priorities. Otherwise look for agreement between the value proposition, prominent calls to action and their actual destinations. A calendar linked from every service page can support an appointment goal. A generic contact link alone is weak evidence. State a supported goal as an inference and proceed without asking for confirmation. If evidence is missing or conflicting, ask which outcome takes priority. Never invent numerical targets or expansion plans.

## Retain project decisions

For implementation and updates, reuse a private project brief if available. Otherwise, in a writable Git repository, use an untracked local note at the path returned by `git rev-parse --git-path dual-site/brief.md` only if outside public output. Separate monorepo sites by relative path. Without suitable private storage, return a reusable summary in chat. For analysis or planning only, write notes only on request.

Keep useful decisions, evidence, status, revisions and open questions. Separate confirmed audiences from assumptions and active locales from requested additions. Revisit changed sources, preserve user annotations and update only affected scope. Report where the note was saved. Never ship it with the site or cite it publicly.
