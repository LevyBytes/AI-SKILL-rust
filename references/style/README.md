# The Style Guide: how rustfmt formats code

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 51 reference pages. It covers indentation, items, statements, expressions, types and `Cargo.toml`, with the reasons behind the choices. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [General formatting rules](introduction/INDEX.md) | Choosing indentation, line width, blank lines, trailing commas, sorting, or the layout of comments and attributes. 8 pages. |
| [Formatting items](items/INDEX.md) | Laying out a function signature, struct, enum, trait, `impl`, `where` clause or the order and grouping of `use` lines. 14 pages. |
| [Formatting statements](statements/INDEX.md) | Breaking a long `let` or `let ... else`, or deciding whether a macro call or expression ends in `;`. 4 pages. |
| [Formatting expressions](expressions/INDEX.md) | Laying out blocks, closures, literals, calls, method chains, `if`, `match` arms or operators. 19 pages. |

## When agents load this subskill

Open when formatting Rust source or `Cargo.toml` by hand, or when checking what `rustfmt` produces and why.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/style-guide/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
