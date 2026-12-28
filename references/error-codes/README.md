# Error codes: cause, example and fix for each E code

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 514 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers every error code the compiler documents, grouped by subject, and the retired codes.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Ownership, borrowing and moves](borrowing-and-moves/INDEX.md) | 31 | Values used after a move, borrowed twice, dropped while borrowed or changed without `mut` |
| [Lifetimes and outlives bounds](lifetimes/INDEX.md) | 25 | Lifetimes that are missing, undeclared, too short or tied to the wrong borrow |
| [Types, casts, calls and fields](types-and-expressions/INDEX.md) | 56 | Mismatched types, invalid casts, missing methods and fields, and wrong arguments |
| [Generics, inference and `impl Trait`](generics/INDEX.md) | 26 | Types that cannot be inferred, and misplaced generic parameters, arguments and `impl Trait` |
| [Traits, implementations and trait objects](traits/INDEX.md) | 82 | Rejected trait bounds, `impl` blocks, associated items and trait objects |
| [Patterns and matching](patterns/INDEX.md) | 28 | Rejected patterns in `match`, `let` and parameters |
| [Loops, closures, coroutines and async](control-flow/INDEX.md) | 19 | `break`, `return`, `yield`, `.await` and closures in the wrong place |
| [Names, imports and visibility](names-and-modules/INDEX.md) | 34 | Names, imports and modules that are missing, private or defined twice |
| [Constants, statics, `unsafe` and literals](constants-and-literals/INDEX.md) | 16 | Failed constant evaluation, missing `unsafe`, and malformed literals and comments |
| [Attributes, representation and unstable features](attributes/INDEX.md) | 41 | Rejected attributes, `repr`, `derive`, doc comments, lint levels and feature gates |
| [Crates, linking, `main` and foreign functions](crates-and-abi/INDEX.md) | 39 | Crates that fail to load, a wrong `main`, and rejected ABIs, linkage and intrinsics |
| [Retired error codes](retired/INDEX.md) | 117 | Codes that older compilers report, for reading old output and articles |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/error_codes/error-index.html) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
