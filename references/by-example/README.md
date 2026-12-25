# Rust by Example: runnable programs by topic

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 203 reference pages. It covers short programs for formatting, custom types, conversions, control flow, functions and closures, modules, generics, traits, macros, error handling, std types, threads, files and testing. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [Error handling](error-handling/INDEX.md) | Wanting short programs that use `panic`, `Option`, `Result`, `?`, combinators, custom errors or iterators of results. 22 pages. |
| [Flow of Control](flow-of-control/INDEX.md) | Wanting short programs with `if`, loops, `match`, destructuring, `if let`, `let-else` or `while let`. 19 pages. |
| [Scoping rules: ownership, borrowing and lifetimes](scoping-rules/INDEX.md) | Wanting short programs that move, borrow or partially move values, or that annotate lifetimes. 19 pages. |
| [Std library types](std-library-types/INDEX.md) | Wanting short programs with `Box`, `Vec`, `String`, `Option`, `Result`, `HashMap`, `HashSet`, `Rc` or `Arc`. 15 pages. |
| [Std misc: threads, files, processes and arguments](std-misc/INDEX.md) | Wanting short programs that start threads, read files, run child processes, parse arguments or call C. 15 pages. |
| [Functions, methods and closures](functions/INDEX.md) | Wanting short programs with functions, methods, closures as arguments and results, or higher-order functions. 12 pages. |
| [Generics](generics/INDEX.md) | Wanting short programs with type parameters, bounds, `where`, newtypes, associated types or phantom types. 12 pages. |
| [Traits](traits/INDEX.md) | Wanting short programs that define, derive, overload or combine traits, or return them with `dyn` and `impl`. 11 pages. |
| [Unsafe Operations and inline assembly](unsafe-operations/INDEX.md) | Wanting short programs with raw pointers, unsafe calls or the `asm!` macro. 11 pages. |
| [Testing](testing/INDEX.md) | Wanting short examples of unit, documentation and integration tests and of dev-dependencies. 9 pages. |
| [Hello World: printing and formatting](hello-world/INDEX.md) | Wanting short programs that print text, implement `Debug` or `Display`, or use format specifiers. 7 pages. |
| [`macro_rules!`](macro-rules/INDEX.md) | Wanting short macros with designators, overloads, repetition, a small language or a variable number of arguments. 7 pages. |

## When agents load this subskill

Open when a short runnable program shows the answer faster than prose: formatting, matching, conversions, error handling or macros.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/rust-by-example/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
