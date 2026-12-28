# Clippy: every lint, configuration and writing new lints

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 992 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers every Clippy lint with its group, its reasons and its example, lint groups, `clippy.toml` options, continuous integration and how Clippy lints are written.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Running Clippy](usage/INDEX.md), [installation](installation.md) | 7 | `cargo clippy`, `clippy-driver`, lint levels, failing on warnings and applying fixes |
| [Configuring Clippy](configuration/INDEX.md), [attributes for crate authors](attributes-for-crate-authors.md) | 33 | `clippy.toml`, lint levels in `Cargo.toml`, the minimum supported Rust version, the options of single lints and `#[clippy::...]` attributes |
| [Every Clippy lint](lint-list/INDEX.md) | 837 | Each lint's meaning, group, default level, example, fix and options |
| [Lint categories](lint-categories-and-default-levels.md), [groups on by default](lint-groups-on-by-default.md), [opt-in groups](opt-in-and-deprecated-lint-groups.md) | 3 | `clippy::all`, `pedantic`, `restriction`, `nursery` and `cargo`, and the level each group starts at |
| [Continuous integration](continuous-integration/INDEX.md) | 4 | GitHub Actions, GitLab CI and Travis CI |
| [Developing Clippy](development/INDEX.md) | 108 | Writing, testing and emitting a lint, inspecting types and macros, and maintaining the project |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/clippy/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
