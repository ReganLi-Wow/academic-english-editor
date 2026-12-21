# Changes

## 3.1.0 · 2026-12-21

- Added a bilingual walkthrough that follows one fictional study through sentence polishing, methods, results, abstract compression, a figure legend, terminology and reviewer correspondence.
- Expanded both repository guides and the installed user guide to describe the full skill, the scope of the original editorial review and the separate public teaching collection.
- Preserved the invocation, existing reference banks, 60 practice cases, 36 review tasks and local tool interfaces.

## 3.0.2 · 2026-12-18

- Added the publishing team, contact address and attribution to the skill and its guide.
- Separated project credits from manuscript output. The editorial guidance, examples, reference data, commands and helper scripts remain compatible with 3.0.1.

## 3.0.1 · 2026-12-18

- Clarified the facts supplied in the practice cases, including table numbers, topic labels, comparison directions and the source of derived percentages.
- Added safeguards against ungrounded numbers and cross-references in practice edits. Tightened guidance for unresolved questions and clarified numeric comparison limits.
- The invocation, lookup formats and task profiles remain compatible with 3.0.0.

## 3.0.0 · 2026-12-18

First distribution under the name **Academic English Editor**. The version continues an earlier v2 editorial method. The public name, task profiles and resource formats have changed, so the major version advances to 3.

### Retained

- Reader-centered editing learned from professional revisions, including cases where an edit should be declined.
- Context-dependent terminology, comparisons between like quantities and a separate check of scientific meaning.
- Proportionate responses for short translations and whole-manuscript work.

### Changed

- The public invocation is `$academic-english-editor`. The English interface shows the release number. Chinese search cues and translation examples remain available.
- New fictional examples replace source-specific text and annotations. The decision bank is organized by writing task.
- The bank expands from 95 entries and 24 patterns to 180 entries and 48 patterns. Entries have English field names, use conditions, pitfalls, examples and references to practice cases or published material.
- Lookup uses `--kind term|pattern|all` and a task-based `--profile` filter. Use `--json` for structured output. Existing integrations should map the new fields before upgrading.

### Added

- 60 practice cases, extended translation examples, section-specific editing, word-limit guidance, a reviewer-response workflow and checks for the consequences of an approved correction.
- A reading guide that separates empirical studies, reporting standards and editorial recommendations and records what was consulted.
- A local numeric comparison utility, resource validation and a behavioral test guide.

### Updating

The folder and invocation remain stable. Set the version in `SKILL.md` metadata, its heading, the interface, this file and the README. Use a new major version for incompatible changes, a minor version for backward-compatible capabilities and a patch version for corrections. Update counts when resources change. Run `python -B -X utf8 scripts/check_resources.py` and exercise the affected behaviors before creating a versioned archive. Keep the source material outside distribution.
