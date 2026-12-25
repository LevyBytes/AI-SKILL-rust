# The Cargo Book: manifests, dependencies, features and commands

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 623 reference pages. It covers the guide, the manifest and configuration reference, dependency resolution, features, workspaces, profiles, build scripts, registries, SemVer rules, unstable features, every command, and the changelog from Cargo 1.30. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [Cargo guide](cargo-guide/INDEX.md) | Learning everyday Cargo work: creating a package, adding dependencies, laying out files, testing, setting up CI, publishing a crate or making builds faster. 28 pages. |
| [Cargo reference](cargo-reference/INDEX.md) | Exact behavior of Cargo matters: a `Cargo.toml` field, a `config.toml` key, an environment variable, dependency resolution, features, profiles, build scripts, registries, SemVer rules, lints or nightly flags. 306 pages. |
| [Cargo commands](cargo-commands/INDEX.md) | Running a `cargo` subcommand or looking up one of its flags, defaults, examples or return codes. 99 pages. |
| [Cargo FAQ](faq/INDEX.md) | Asking why Cargo behaves or was designed in a certain way: rebuilds, version conflicts, the lock file in Git, offline use or disk space. 11 pages. |
| [Cargo changelog](changelog/INDEX.md) | Finding the Cargo version that added, changed or fixed something. 167 pages. |
| [Glossary of Cargo terms](appendix-glossary/INDEX.md) | A word in the Cargo documentation, such as crate, package, target, feature or registry, needs its exact meaning. 8 pages. |

## When agents load this subskill

Open when a `Cargo.toml`, dependency, feature, workspace, profile, build script, registry or `cargo` subcommand is involved.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/cargo/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
