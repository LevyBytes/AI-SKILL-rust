# The Style Guide: how rustfmt formats code

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 51 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers indentation, items, statements, expressions, types and `Cargo.toml`, with the reasons behind the choices.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [General formatting rules](introduction/INDEX.md), [guiding principles](guiding-principles-and-rationale.md) | 9 | Indentation, line width, blank lines, trailing commas, sorting, comments, attributes, and the reasons behind the rules |
| [Items](items/INDEX.md) | 14 | Function signatures, structs, enums, traits, `impl`, `where` clauses and the order of `use` lines |
| [Statements](statements/INDEX.md) | 4 | Long `let` and `let ... else` statements, and when a macro call or expression ends in `;` |
| [Expressions](expressions/INDEX.md) | 19 | Blocks, closures, literals, calls, method chains, `if`, `match` arms and operators |
| [Types and bounds](types-and-bounds.md) | 1 | Spacing and breaking long types, `+` bounds and `use<..>` bounds |
| [Names and other advice](names-and-other-advice.md) | 1 | `snake_case`, `UpperCamelCase`, `SCREAMING_SNAKE_CASE`, and expressions in place of mutable variables |
| [`Cargo.toml` conventions](cargo-toml-conventions.md) | 1 | Key order, arrays, and the description and license of a manifest |
| [Style editions](rust-style-editions.md), [nightly syntax](nightly.md) | 2 | The formatting each edition uses by default, and formatting script frontmatter |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/style-guide/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
