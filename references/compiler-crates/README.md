# proc_macro and test: crates shipped with the compiler

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 97 reference pages. It covers the token types procedural macros work with and the unstable benchmark and test harness crate. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [`proc_macro` crate](proc-macro/INDEX.md) | A procedural macro reads or builds tokens: `TokenStream`, `Group`, `Ident`, `Punct`, `Literal` or `Span`. 56 pages. |
| [`test` crate](test-harness/INDEX.md) | Writing nightly benchmarks with `Bencher` or driving the built-in test harness from code. 41 pages. |

## When agents load this subskill

Open when a procedural macro handles `TokenStream`, `Span` or `Literal`, or when nightly benchmarks use `Bencher`.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/proc_macro/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
