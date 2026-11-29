# Publication checks

Before every publication:

1. Verify dates, sources, media rights and the magazine identity.
2. Place a short reader-importance block after the article heading/deck. Use `article-importance-block.py` with one to three editor-verified sentences. State what changes for readers and separate proposals from adopted policy. Do not derive factual sentences from a title alone. Existing articles are not bulk-summarized.
3. Run `python scripts/publication-title-gate.py`. The reviewed baseline permits only unchanged third-party titles and compound-word contexts. Any new context stops the push and needs semantic review, never an automatic allowlist addition.
4. Inspect phone and desktop pixels. Verify links and embedded-video titles, magazine/section matching and publication dates.
5. For the general magazine, run `python scripts/sync-broadcast-rss.py` during publication. The snapshot excludes the Innovation sections; content dates and public release dates are kept separate.
6. Update the publication manifest immediately when new articles are published. A UI-only correction does not count as a new article.

Publish through `scripts/publish-checked.sh origin HEAD:main`, which runs the title gate and whitespace check before pushing. Do not rely on Git hooks: the execution environment can disable them. Preserve media on Drive and do not copy new large media into this repository.

Image credit standard: description, creator, provider, rights, verified original URL, and edits. Use `article-image-credit.py` only with inspected rights evidence. Preserve existing captions and merge manually rather than duplicate. A publicly viewable image is not automatically reusable. Keep illustration vs documentary-photo qualifications.


## History daily-event quality hold (2026-11-28)

Do not publish a date anniversary as a short encyclopedia summary. Operational review floor: 1600 Korean body characters (not a user-ordered numerical rule), primary evidence plus independently authored historical analysis from at least two directly read sources, chronology, causal limits, actors and competing interests, and limits of present-day analogy. Repetition does not meet the floor. Hold substandard drafts privately. The Nov28 Tehran feature is withdrawn; originals are retained privately and in version history. Any rewritten withdrawn article requires owner approval before republication.

2026-11-29 22:27: No standalone verification/reporting scope block in any language, including collapsed details. Remove at generation stage; source/check limits belong only to bottom key references. The publication gate rejects reappearance. Keep original article body and key sources unchanged during the one-time removal.

Publication and revision status: always use publish-checked.sh. It rebuilds and commits the publication manifest from HTML and content commit timestamps before pushing. Layout corrections change modified_at, never published_at or the new-article count. New article HTML must carry publication metadata.
