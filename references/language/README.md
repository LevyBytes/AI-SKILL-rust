# The Rust Reference: syntax, semantics and layout

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 509 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers lexical structure and grammar, macros, items, attributes, expressions, patterns, the type system, type layout, destructors and temporaries, name resolution, inline assembly, const evaluation, ABI and linkage, with the rule identifiers the Reference assigns.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Lexical structure](lexical-structure/INDEX.md), [notation](notation.md) | 26 | Keywords, identifiers, comments, literals, lifetimes, punctuation, reserved prefixes, and reading the grammar rules |
| [Macros](macros/INDEX.md) | 21 | `macro_rules!` matchers, repetitions, fragment specifiers, scope and `$crate`, and procedural macros |
| [Crates and source files](crates-and-source-files.md), [`main` functions](main-functions-and-no-main.md), [crate names](the-crate-name-attribute.md), [conditional compilation](conditional-compilation/INDEX.md) | 15 | How a source file becomes a crate, allowed `main` signatures, `#[cfg(...)]`, `cfg_attr`, `cfg!` and `cfg_select!` |
| [Items](items/INDEX.md) | 76 | `mod`, `use`, `fn`, `struct`, `enum`, `union`, `const`, `static`, `trait`, `impl` and `extern` |
| [Attributes](attributes/INDEX.md) | 44 | Each built-in attribute, the arguments it takes and where it can stand |
| [Statements and expressions](statements-and-expressions/INDEX.md) | 85 | How operators, calls, blocks, loops, `if`, `match` and `let` are evaluated and typed |
| [Patterns](patterns/INDEX.md) | 20 | `ref`, `@`, `..`, ranges, slices, or-patterns, refutability and binding modes |
| [Type system](type-system/INDEX.md), [special types and traits](special-types-and-traits/INDEX.md) | 88 | Types, memory layout, bounds, coercions, variance, lifetime elision, destructors, and the types the compiler treats specially |
| [Names](names/INDEX.md) | 37 | Namespaces, scopes, preludes, paths, name resolution and visibility |
| [Memory model](memory-model.md), [allocation and variables](memory-allocation-and-variables.md), [global allocator](the-global-allocator-attribute.md) | 3 | What a byte can hold, where values are stored, initialization, and the `global_allocator` attribute |
| [Constant evaluation](constant-evaluation/INDEX.md) | 5 | What constants, `const fn` and array lengths can use |
| [Linkage](crate-types-and-linkage.md), [C runtimes](static-and-dynamic-c-runtimes.md), [mixed codebases](mixed-rust-and-foreign-codebases.md), [ABI](application-binary-interface/INDEX.md), [Windows subsystem](the-windows-subsystem-attribute.md) | 8 | Crate types, static and dynamic C libraries, linking with C and C++, symbol names and sections, and Windows programs without a console |
| [Inline assembly](inline-assembly/INDEX.md) | 26 | `asm!`, `naked_asm!` and `global_asm!`: operands, registers, clobbers, options and directives |
| [Unsafety](unsafety/INDEX.md), [panic](panic/INDEX.md) | 10 | Operations that need `unsafe`, undefined behavior, panic strategies, panic handlers and unwinding |
| [Appendices](appendices/INDEX.md), [about the Reference](about-the-reference.md), [using the Reference](how-to-use-this-book.md) | 45 | The complete grammar, a syntax index, macro follow sets, a glossary, and the conventions of the text |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/reference/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
