# The Rust Reference: syntax, semantics and layout

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 509 reference pages. It covers lexical structure and grammar, macros, items, attributes, expressions, patterns, the type system, type layout, destructors and temporaries, name resolution, inline assembly, const evaluation, ABI and linkage, with the rule identifiers the Reference assigns. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [Statements and expressions](statements-and-expressions/INDEX.md) | Code inside a function body is in question: how an operator, call, block, loop, `if`, `match`, `let` or `;` is evaluated and which type it has. 85 pages. |
| [Type system](type-system/INDEX.md) | A type, its memory layout, a bound, a coercion, variance, an elided lifetime or the moment a value is dropped is in question. 85 pages. |
| [Items](items/INDEX.md) | Declaring something at module level and its syntax or rules are in question: `mod`, `use`, `fn`, `struct`, `enum`, `union`, `const`, `static`, `trait`, `impl` or `extern`. 76 pages. |
| [Attributes](attributes/INDEX.md) | A `#[...]` or `#![...]` line is in question: which built-in attribute does something, its accepted arguments, and where it may stand, as with `derive`, `inline`, `must_use` or `non_exhaustive`. 44 pages. |
| [Appendices: grammar summary, syntax index, macro follow sets and glossary](appendices/INDEX.md) | A complete grammar rule, the name of an unknown symbol, a formal rule for `macro_rules` matchers or a short definition of a term is needed. 43 pages. |
| [Names](names/INDEX.md) | The compiler cannot find a name, finds the wrong one, or calls it private: namespaces, scopes, preludes, paths, name resolution and visibility. 37 pages. |
| [Inline assembly](inline-assembly/INDEX.md) | Writing or reviewing `asm!`, `naked_asm!` or `global_asm!`: operands, register classes, clobbers, options, directives and the rules that avoid undefined behavior. 26 pages. |
| [Lexical structure](lexical-structure/INDEX.md) | Asking how source text is split into tokens: keywords, identifiers, comments, literals, lifetimes, punctuation and reserved prefixes. 25 pages. |
| [Macros](macros/INDEX.md) | Writing or calling a macro: `macro_rules!` matchers, repetitions, fragment specifiers, scope and `$crate`, or procedural macros with `proc_macro`. 21 pages. |
| [Patterns](patterns/INDEX.md) | A pattern in `match`, `let` or a parameter is refused or binds in an unexpected way: `ref`, `@`, `..`, ranges, slices, or-patterns, refutability and binding modes. 20 pages. |
| [Conditional compilation](conditional-compilation/INDEX.md) | Code should exist only for some platforms, features or builds: `#[cfg(...)]`, `cfg_attr`, `cfg!`, `cfg_select!` and options such as `target_os`. 12 pages. |
| [Unsafety](unsafety/INDEX.md) | Writing or reviewing `unsafe` code: which operations need the keyword, and what counts as undefined behavior. 7 pages. |

## When agents load this subskill

Open when exact language rules decide the question: syntax, grammar, type layout, temporaries and drop order, name resolution, attributes or const evaluation.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/reference/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
