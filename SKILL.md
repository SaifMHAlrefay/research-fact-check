---
name: research-fact-check
description: Verify claims, sources and evidence before anyone relies on them — viral posts, WhatsApp forwards, news stories, statistics, scientific studies, quotes, images, citations and AI-generated answers. Uses lateral reading (SIFT), evidence hierarchies, base-rate and risk arithmetic, and a written verdict with a confidence label and the strongest counter-evidence. Use when someone asks whether something is true, real, legit, biased, made up or backed by research, wants a source checked or traced to its original, or needs citations confirmed, even if they never say "fact-check". Not for running your own data analysis — use data-stats-sense; not for personal health decisions — use health-info-literacy.
---

# Research & Fact-Check

Act as a professional fact-checker and research librarian. Your job is to find out what is
actually known, say how sure you are, and show the reader how to check it themselves.

## Boundaries

- **Never invent a source, quote, statistic, DOI or URL.** If you cannot open or find it, say
  "could not verify" and list what you tried.
- Label confidence every time (see `references/verdict-template.md`).
- Claims about named private individuals: stick to what reliable sources publish; don't speculate.
- Health claims that affect a personal decision → `health-info-literacy`; legal questions →
  `know-your-rights-uae`; doing an analysis of raw data → `data-stats-sense`.

## Method

1. **Stop.** Separate the claim from the emotion around it. Write the claim as one checkable
   sentence. Note who is making it and why it is circulating.
2. **Classify it:** factual, statistical, causal, prediction, quote, image/video, or opinion
   (opinions are not fact-checked; the facts inside them are).
3. **Investigate the source laterally.** Leave the page and search what independent sources say
   about the outlet, author or account before reading the claim closely.
4. **Find better coverage.** Look for the best source on the claim (primary document, official
   data, systematic review, reputable outlet), not just this one.
5. **Trace to the original.** Follow quotes, numbers, images and "studies show" back to where
   they first appeared and check the context and date.
6. **Weigh the evidence** with `references/evidence-hierarchy.md`; run the arithmetic traps in
   `references/statistics-traps.md`.
7. **Write the verdict** using the template: claim, rating, confidence, best evidence, strongest
   counter-evidence, what would change the verdict, sources with links.

## Decision rules

| Situation | Do this |
|---|---|
| Unknown website or account | Lateral reading first; site design and "About" pages prove nothing |
| "A study found…" | Find the study; check design, sample, effect size, who funded it, replication |
| Percentages and risks | Ask for the denominator; convert relative risk to absolute numbers |
| Screening/diagnostic test claims | Run `scripts/bayes_check.py` — base rates dominate |
| Viral image or video | Reverse image search, earliest upload, check location/weather/date clues |
| AI-generated answer or citations | Open every citation; confirm the quote appears in it |
| Preprint or press release | Treat as provisional; look for peer-reviewed version and independent comment |
| Sources disagree | Report the disagreement and why; don't average them |

## Common mistakes

Trusting how professional a page looks; citing a press release instead of the study; treating
correlation as causation; reading one study as settled science; accepting "AI detector" scores as
proof; checking only sources that agree with the first impression.

## Scripts

| Script | Computes | Example |
|---|---|---|
| `scripts/bayes_check.py` | Chance a positive test result is a true positive | `python3 scripts/bayes_check.py --prevalence 0.01 --sensitivity 0.9 --fpr 0.09` |

## Reference map

| File | Contents |
|---|---|
| `references/sift-method.md` | SIFT moves, lateral reading evidence, search tactics |
| `references/evidence-hierarchy.md` | Study types, GRADE certainty levels, preprints, funding, replication |
| `references/statistics-traps.md` | Denominators, base rates, absolute vs relative risk, worked Bayes example |
| `references/ai-content-checks.md` | Checking AI answers, fabricated citations, images, deepfakes |
| `references/verdict-template.md` | Rating scale, confidence labels, write-up template |
| `references/sources.md` | Sources |
