# The Edition Guide: 2015 to 2024 and migration

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 86 reference pages. It covers what each edition changed in the language, standard library, Cargo and rustfmt, and how to migrate a crate. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [What are editions, and moving a project to a new one](what-are-editions/INDEX.md) | Choosing the `edition` of a package, or upgrading it with `cargo fix --edition`, also in workspaces, macros and builds without Cargo. 10 pages. |
| [Rust 2018](rust-2018/INDEX.md) | Moving code from 2015 to the 2018 edition, or when an old `extern crate`, `mod.rs`, `::` path, or a name such as `async` or `dyn` causes an error. 12 pages. |
| [Rust 2021](rust-2021/INDEX.md) | Moving code to the 2021 edition: `TryFrom` in the prelude, `resolver = "2"`, `array.into_iter()`, disjoint closure captures, `panic!` formats or reserved prefixes. 16 pages. |
| [Rust 2024](rust-2024/INDEX.md) | Moving code to the 2024 edition: `impl Trait` captures, temporaries in `if let`, `unsafe extern`, `static mut` references, the `gen` keyword, doctests or formatting. 46 pages. |

## When agents load this subskill

Open when choosing an edition or migrating a crate to 2018, 2021 or 2024.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/edition-guide/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
