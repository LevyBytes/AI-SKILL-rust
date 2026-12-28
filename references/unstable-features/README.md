# The Unstable Book: feature gates and -Z flags

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 203 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers nightly language features, library features with the items each one gates, `-Z` compiler flags and compiler environment variables, with tracking issues.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Language features](language-features/INDEX.md) | 93 | Syntax, types, attributes and target features that `#![feature(...)]` turns on |
| [Library features](library-features/INDEX.md) | 40 | Nightly library APIs with their gates and tracking issues |
| [Compiler flags](compiler-flags/INDEX.md) | 66 | The `-Z` options of nightly `rustc` |
| [Compiler environment variables](compiler-environment-variables/INDEX.md) | 3 | Variables that change how nightly `rustc` behaves or what it logs |
| [About the Unstable Book](the-unstable-book.md) | 1 | Turning on a nightly feature, and how current its documentation is |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/unstable-book/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
