# The rustc development guide: working on the compiler

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 741 reference pages. It covers building, testing, debugging and contributing to `rustc`, bootstrapping, queries, the AST, HIR, THIR and MIR, type checking, trait solving, borrow checking, code generation and debug information. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [Getting started with compiler contributions](getting-started/INDEX.md) | Making a first contribution to the Rust compiler: choosing work, finding people who can help and opening a pull request. 4 pages. |
| [Building and debugging `rustc`](building-and-debugging-rustc/INDEX.md) | Building, testing, debugging or profiling the Rust compiler from its source tree. 165 pages. |
| [Contributing to Rust](contributing-to-rust/INDEX.md) | Following the project's procedures: pull requests, Git, reviews, new features, stabilization, editions and conventions. 96 pages. |
| [Bootstrapping](bootstrapping/INDEX.md) | Asking how the Rust compiler builds itself in stages, or changing and debugging the `bootstrap` tool. 15 pages. |
| [High-level compiler architecture](high-level-compiler-architecture/INDEX.md) | Asking how `rustc` is organized as a whole: compilation phases, crates, queries, memory, parallelism, rustdoc and experimental backends. 76 pages. |
| [Source code representation: AST, HIR, THIR and MIR](source-code-representation/INDEX.md) | Asking which intermediate form a compiler stage works on and how it is built. 46 pages. |
| [Supporting infrastructure](supporting-infrastructure/INDEX.md) | Adding a command-line flag, driving `rustc` as a library, or writing its errors and lints. 45 pages. |
| [Analysis: types, traits and borrow checking](analysis/INDEX.md) | Compiler work concerns the type system, trait solving, lifetimes, patterns or checks on MIR. 201 pages. |
| [From MIR to binaries, with glossary and background](mir-to-binaries/INDEX.md) | Work concerns MIR optimization, const evaluation, LLVM, linking or debug info, or a compiler term is unknown. 92 pages. |

## When agents load this subskill

Open when building, testing, debugging or contributing to `rustc` itself: queries, HIR, MIR, the trait solver, borrow checker or bootstrap.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://rustc-dev-guide.rust-lang.org/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
