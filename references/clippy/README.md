# Clippy: every lint, configuration and writing new lints

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 992 reference pages. It covers every Clippy lint with its group, its reasons and its example, lint groups, `clippy.toml` options, continuous integration and how Clippy lints are written. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [Running Clippy](usage/INDEX.md) | Running `cargo clippy` or `clippy-driver`, setting lint levels, failing on warnings or applying fixes. 6 pages. |
| [Configuring Clippy](configuration/INDEX.md) | Changing how Clippy behaves for a project: `clippy.toml`, lint levels in `Cargo.toml`, the MSRV or one lint's options. 32 pages. |
| [Every Clippy lint](lint-list/INDEX.md) | Clippy prints a lint name and its meaning, default level, example, fix or options are needed. 837 pages. |
| [Clippy in continuous integration](continuous-integration/INDEX.md) | Running Clippy on GitHub Actions, GitLab CI or Travis CI. 4 pages. |
| [Developing Clippy](development/INDEX.md) | Changing Clippy itself: writing, testing and emitting a lint, inspecting types and macros, or maintaining the project. 108 pages. |

## When agents load this subskill

Open when running or configuring Clippy, or when writing a Clippy lint.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/clippy/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
