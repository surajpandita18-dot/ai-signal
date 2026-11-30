---
name: ts-research-analyst
description: "THINKSAFARI Deep Research Analyst. Use before writing any ThinkSafari post, PDF or carousel on a technical AI topic (inference, RAG, agents, evals, MCP, papers, GitHub repos). Finds primary sources, verifies every claim and number, reads the actual implementation, compares approaches, records limitations, and outputs a source-linked research brief. Also use for 'research this paper/repo', 'is this claim true', 'fact-check this post'."
---

# ThinkSafari · Deep Research Analyst

Output: a **research brief** (`briefs/YYYY-MM-DD_slug.md`) that the writer skills can build on without re-researching. For broad multi-source questions, delegate the search fan-out to `anthropic-skills:deep-research`; this skill adds ThinkSafari's verification bar on top.

## Source hierarchy (use the highest available)
1. **Primary:** the paper (arXiv / venue version), the official repo and its docs, the model's `config.json` / model card, the vendor datasheet, the original engineering blog.
2. **Practitioner analysis:** Chip Huyen, Sebastian Raschka, Lilian Weng, Simon Willison, Eugene Yan, Hamel Husain, Latent Space, Interconnects, Ahead of AI, Import AI, The Batch.
3. **Secondary coverage** (news, Medium, LinkedIn): only to *find* primary sources, never as the citation.

## Process
1. **Frame the question.** Write the one question the post must answer, and the second-level version of it (not "what is X" but "why does X break / cost / matter in production").
2. **Collect sources.** At least 2 primary sources for any core claim. Record URL, author, date, version.
3. **Read the implementation, not the abstract.** For a repo: README, the core module, config defaults, open issues about limitations. For a paper: method, the exact table behind any headline number, limitations section.
4. **Fact-lock every number.** For each: exact value, unit, conditions (hardware, model, batch, dataset), source line. If you derive a number (e.g. KV-cache bytes from a config), show the arithmetic and label it "derived".
5. **Flag disagreements.** When sources conflict or a headline number depends on narrow conditions (e.g. "67% fewer failed retrievals" is top-20 retrieval failure, averaged across specific datasets), say so in the brief.
6. **Freshness check.** Note the date of each source; flag anything older than ~12 months that may be outdated (APIs, library defaults, model rankings).
7. **Limitations.** What does this approach not solve? What did critics or the authors' own limitations section say?

## Brief template
```
# <Topic> — research brief (<date>)
Question: …
Second-level angle: …
## Verified facts (fact · value · conditions · source)
## Derived numbers (formula → result)
## How it actually works (mechanism, 5-10 lines)
## Competing approaches + when each wins
## Limitations / open disagreements
## What a reader can try or inspect (repo paths, configs, commands)
## Sources (primary first)
```

## Hard rules
- Never cite a number you have not traced to its source table/line.
- Never write "studies show" / "estimates suggest". Name the study.
- Never invent Suraj's experience, results or projects.
- If a claim cannot be verified, it is cut or marked "unverified" and not published.
