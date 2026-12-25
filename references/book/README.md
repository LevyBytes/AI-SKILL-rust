# The Rust Programming Language: ownership, traits, async and projects

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 543 reference pages. It covers ownership and borrowing, structs, enums and patterns, modules, collections, error handling, generics, traits and lifetimes, tests, closures and iterators, smart pointers, concurrency, async, macros, and the guessing game, `minigrep` and web server projects. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [Advanced Features](advanced-features/INDEX.md) | Needing unsafe Rust, associated types, supertraits, the never type, unsized types, function pointers or macros. 44 pages. |
| [Fundamentals of Asynchronous Programming: Async, Await, Futures, and Streams](fundamentals-of-asynchronous-programming/INDEX.md) | Writing `async` code: awaiting futures, spawning tasks, passing messages, streams, or `Pin` errors. 34 pages. |
| [Smart Pointers](smart-pointers/INDEX.md) | Choosing or using `Box<T>`, `Rc<T>`, `RefCell<T>` or `Weak<T>`, or implementing `Deref` and `Drop`. 33 pages. |
| [Generic Types, Traits, and Lifetimes](generic-types-traits-and-lifetimes/INDEX.md) | Writing code for many types, stating what a type must be able to do, or fixing lifetime errors. 32 pages. |
| [Final Project: Building a Multithreaded Web Server](web-server-project/INDEX.md) | Writing an HTTP server on `TcpListener`, a thread pool of workers, and its clean shutdown. 31 pages. |
| [Common Programming Concepts](common-programming-concepts/INDEX.md) | Looking up Rust's variables, basic types, functions, comments, `if` or loops. 30 pages. |
| [Writing Automated Tests](writing-automated-tests/INDEX.md) | Writing tests, reading `cargo test` output, choosing which tests run, or deciding where they live. 29 pages. |
| [An I/O Project: Building a Command Line Program](an-i-o-project-building-a-command-line/INDEX.md) | Building `minigrep`: arguments, files, error handling, tests, environment variables and standard error. 28 pages. |
| [Understanding Ownership](understanding-ownership/INDEX.md) | Learning why values move, when memory is freed, and how references and slices borrow. 25 pages. |
| [Common Collections](common-collections/INDEX.md) | Storing a changing number of values in a vector, a string or a hash map. 25 pages. |
| [Patterns and Matching](patterns-and-matching/INDEX.md) | Writing or reading a pattern in `match`, `let`, `if let`, loops or parameters, or the compiler calls one refutable. 25 pages. |
| [Appendix](appendix/INDEX.md) | Looking up keywords, operators, derivable traits, development tools, editions or Rust's release process. 23 pages. |

## When agents load this subskill

Open when learning a Rust concept from its explanation: ownership, traits, lifetimes, closures, async, modules, testing or the book's projects.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/book/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
