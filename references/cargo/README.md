# The Cargo Book: manifests, dependencies, features and commands

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 623 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers the guide, the manifest and configuration reference, dependency resolution, features, workspaces, profiles, build scripts, registries, SemVer rules, unstable features, every command, and the changelog from Cargo 1.30.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Cargo guide](cargo-guide/INDEX.md), [installation](installation.md), [first steps](first-steps-with-cargo.md), [about the Cargo Book](the-cargo-book.md) | 31 | Installing Cargo, creating a package, adding dependencies, file layout, tests, CI, publishing a crate and faster builds |
| [Cargo reference](cargo-reference/INDEX.md) | 306 | `Cargo.toml` fields, `config.toml` keys, environment variables, dependency resolution, features, profiles, build scripts, registries, SemVer rules, lints and nightly flags |
| [Cargo commands](cargo-commands/INDEX.md) | 99 | Every `cargo` subcommand with its flags, defaults, examples and exit codes |
| [Cargo FAQ](faq/INDEX.md), [Git authentication](git-authentication.md) | 12 | Rebuilds, version conflicts, the lock file in Git, offline use, disk space and private repositories |
| [Glossary](appendix-glossary/INDEX.md) | 8 | The exact meaning of crate, package, target, feature, registry and other terms |
| [Cargo changelog](changelog/INDEX.md) | 167 | What each Cargo version added, changed or fixed, from 1.30 |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/cargo/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
