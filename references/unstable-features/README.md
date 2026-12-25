# The Unstable Book: feature gates and -Z flags

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 203 reference pages. It covers nightly language features, library features with the items each one gates, `-Z` compiler flags and compiler environment variables, with tracking issues. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [Unstable compiler flags](compiler-flags/INDEX.md) | Passing a `-Z` option to nightly `rustc`. 66 pages. |
| [Unstable language features](language-features/INDEX.md) | `#![feature(...)]` enables syntax, types, attributes or target features the stable compiler rejects. 93 pages. |
| [Unstable library features](library-features/INDEX.md) | `error[E0658]` names a library feature, or when a nightly library API needs its gate and tracking issue. 40 pages. |
| [Compiler environment variables](compiler-environment-variables/INDEX.md) | An environment variable changes how nightly `rustc` behaves or what it logs. 3 pages. |

## When agents load this subskill

Open when nightly code names a `#![feature(...)]` gate or a `-Z` flag.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/unstable-book/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
