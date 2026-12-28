# The Edition Guide: 2015 to 2024 and migration

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 86 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers what each edition changed in the language, standard library, Cargo and rustfmt, and how to migrate a crate.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [About editions](what-are-editions/INDEX.md), [introduction](about-the-edition-guide.md) | 11 | Choosing a package's `edition`, upgrading with `cargo fix --edition`, workspaces, macros and builds without Cargo |
| [Rust 2015](rust-2015-default-edition.md) | 1 | The default edition |
| [Rust 2018](rust-2018/INDEX.md) | 12 | Module paths, `extern crate`, `mod.rs`, and the names `async` and `dyn` |
| [Rust 2021](rust-2021/INDEX.md) | 16 | `TryFrom` in the prelude, `resolver = "2"`, `array.into_iter()`, closure captures, `panic!` formats and reserved prefixes |
| [Rust 2024](rust-2024/INDEX.md) | 46 | `impl Trait` captures, temporaries in `if let`, `unsafe extern`, references to `static mut`, the `gen` keyword, doctests and formatting |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/edition-guide/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
