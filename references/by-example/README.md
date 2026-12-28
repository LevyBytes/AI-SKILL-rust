# Rust by Example: runnable programs by topic

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 203 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers short programs for formatting, custom types, conversions, control flow, functions and closures, modules, generics, traits, macros, error handling, std types, threads, files and testing.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Hello World](hello-world/INDEX.md) | 7 | Printing, `Debug`, `Display` and format specifiers |
| [Primitives](primitives/INDEX.md), [custom types](custom-types/INDEX.md), [types](types/INDEX.md), [conversion](conversion/INDEX.md) | 18 | Literals, operators, tuples, arrays, slices, structs, enums, constants, casts, inference, `From`, `Into`, `TryFrom` and `FromStr` |
| [Variable bindings](variable-bindings/INDEX.md), [expressions](expressions.md) | 6 | `let`, `mut`, shadowing, freezing and the value of a block |
| [Flow of control](flow-of-control/INDEX.md) | 19 | `if`, loops, `match`, destructuring, `if let`, `let-else` and `while let` |
| [Functions](functions/INDEX.md) | 12 | Functions, methods, closures as arguments and results, and higher-order functions |
| [Modules](modules/INDEX.md), [library crates](building-and-linking-a-library-crate.md), [Cargo](cargo/INDEX.md) | 10 | `mod`, `pub`, `use`, module files, linking a library crate, dependencies, tests and build scripts |
| [Attributes](attributes/INDEX.md) | 4 | Lints, crate types and conditional compilation |
| [Generics](generics/INDEX.md), [traits](traits/INDEX.md) | 23 | Type parameters, bounds, `where`, newtypes, associated and phantom types, and defining, deriving, combining and returning traits |
| [Scoping rules](scoping-rules/INDEX.md) | 19 | Moves, partial moves, borrowing and lifetime annotations |
| [`macro_rules!`](macro-rules/INDEX.md) | 7 | Designators, overloads, repetition, a small language and a variable number of arguments |
| [Error handling](error-handling/INDEX.md) | 22 | `panic`, `Option`, `Result`, `?`, combinators, custom errors and iterators of results |
| [Standard library types](std-library-types/INDEX.md), [threads, files and processes](std-misc/INDEX.md) | 30 | `Box`, `Vec`, `String`, `HashMap`, `HashSet`, `Rc` and `Arc`; starting threads, reading files, running child processes, arguments and calls to C |
| [Testing](testing/INDEX.md), [documentation](meta/INDEX.md) | 13 | Unit, documentation and integration tests, dev-dependencies, `rustdoc` and the Playground |
| [Unsafe operations](unsafe-operations/INDEX.md) | 11 | Raw pointers, unsafe calls and `asm!` |
| [Raw identifiers](raw-identifiers.md), [chapter list](rust-by-example.md) | 2 | Names that became keywords in a later edition, and the list of chapters |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/rust-by-example/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
