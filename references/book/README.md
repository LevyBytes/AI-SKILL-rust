# The Rust Programming Language: ownership, traits, async and projects

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 543 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers ownership and borrowing, structs, enums and patterns, modules, collections, error handling, generics, traits and lifetimes, tests, closures and iterators, smart pointers, concurrency, async, macros, and the guessing game, `minigrep` and web server projects.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Getting Started](getting-started/INDEX.md), [introduction](introduction/INDEX.md), [foreword](foreword.md), [editions and formats of the Book](the-rust-programming-language.md) | 18 | Installing Rust, a first program with `rustc`, a first Cargo project, and who the Book is for |
| [Programming a Guessing Game](programming-a-guessing-game/INDEX.md) | 18 | A small complete program: input, the `rand` crate, comparison and loops |
| [Common Programming Concepts](common-programming-concepts/INDEX.md) | 30 | Variables, basic types, functions, comments, `if` and loops |
| [Understanding Ownership](understanding-ownership/INDEX.md) | 25 | Moves, freeing memory, references, borrowing and slices |
| [Structs](structs/INDEX.md), [Enums and Pattern Matching](enums-and-pattern-matching/INDEX.md) | 34 | Defining, printing and adding methods to structs; enum variants, `Option`, `match`, `if let` and `let...else` |
| [Packages, Crates, and Modules](packages-crates-and-modules/INDEX.md) | 21 | Splitting code into crates, modules and files, with paths and visibility |
| [Common Collections](common-collections/INDEX.md) | 25 | Vectors, strings and hash maps |
| [Error Handling](error-handling/INDEX.md) | 16 | `panic!`, `Result`, the `?` operator and types that validate their input |
| [Generic Types, Traits, and Lifetimes](generic-types-traits-and-lifetimes/INDEX.md) | 32 | Code for many types, trait bounds and lifetime annotations |
| [Writing Automated Tests](writing-automated-tests/INDEX.md) | 29 | Writing tests, choosing which ones run, unit and integration tests |
| [Building a Command Line Program](an-i-o-project-building-a-command-line/INDEX.md) | 28 | The `minigrep` project: arguments, files, errors, tests, environment variables and standard error |
| [Closures and Iterators](functional-language-features-iterators/INDEX.md) | 19 | Closures, the `Fn` traits, iterator chains and their speed |
| [More about Cargo and Crates.io](more-about-cargo-and-crates-io/INDEX.md) | 18 | Release profiles, documenting and publishing a crate, workspaces |
| [Smart Pointers](smart-pointers/INDEX.md) | 33 | `Box<T>`, `Rc<T>`, `RefCell<T>`, `Weak<T>`, `Deref` and `Drop` |
| [Fearless Concurrency](fearless-concurrency/INDEX.md) | 18 | Threads, message passing, `Mutex<T>` and `Arc<T>` |
| [Asynchronous Programming](fundamentals-of-asynchronous-programming/INDEX.md) | 34 | `async` and `await`, futures, tasks, message passing, streams and `Pin` |
| [Object-Oriented Features](object-oriented-programming-features/INDEX.md) | 22 | `dyn Trait` objects, polymorphism and the state pattern |
| [Patterns and Matching](patterns-and-matching/INDEX.md) | 25 | Where patterns are used, refutability and pattern syntax |
| [Advanced Features](advanced-features/INDEX.md) | 44 | Unsafe Rust, associated types, supertraits, the never type, unsized types, function pointers and macros |
| [Building a Multithreaded Web Server](web-server-project/INDEX.md) | 31 | An HTTP server on `TcpListener`, a pool of worker threads and a clean shutdown |
| [Appendix](appendix/INDEX.md) | 23 | Keywords, operators, derivable traits, development tools, editions and the release process |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/book/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
