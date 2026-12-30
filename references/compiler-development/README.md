# The rustc development guide: working on the compiler

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 741 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers building, testing, debugging and contributing to `rustc`, bootstrapping, queries, the AST, HIR, THIR and MIR, type checking, trait solving, borrow checking, code generation and debug information.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Getting started](getting-started/INDEX.md), [about the guide](about-this-guide.md) | 5 | Choosing work, finding people who can help, opening a first pull request, and other sources |
| [Building and debugging `rustc`](building-and-debugging-rustc/INDEX.md) | 165 | Building, testing, debugging and profiling the compiler from its source tree |
| [Contributing to Rust](contributing-to-rust/INDEX.md) | 96 | Pull requests, Git, reviews, new features, stabilization, editions and conventions |
| [Bootstrapping](bootstrapping/INDEX.md) | 15 | How the compiler builds itself in stages, and the `bootstrap` tool |
| [Compiler architecture](high-level-compiler-architecture/INDEX.md) | 76 | Compilation phases, crates, queries, memory, parallelism, rustdoc and experimental backends |
| [Source code representation](source-code-representation/INDEX.md) | 46 | The AST, HIR, THIR and MIR, and how each one is built |
| [Supporting infrastructure](supporting-infrastructure/INDEX.md) | 45 | Adding command-line flags, driving `rustc` as a library, and writing errors and lints |
| [Analysis](analysis/INDEX.md) | 201 | The type system, trait solving, lifetimes, patterns, borrow checking and checks on MIR |
| [From MIR to binaries](mir-to-binaries/INDEX.md) | 92 | MIR optimization, const evaluation, LLVM, linking and debug information, with a glossary and background reading |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://rustc-dev-guide.rust-lang.org/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
