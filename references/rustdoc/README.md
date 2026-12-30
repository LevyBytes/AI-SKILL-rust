# The rustdoc Book: doc comments, doctests and intra-doc links

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 120 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers what to document, the `#[doc]` attribute, doctests, linking by name, rustdoc lints, search, and stable and unstable options.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [First steps](what-is-rustdoc/INDEX.md) | 4 | Running `rustdoc` and `cargo doc` on a crate or a Markdown file |
| [Writing documentation](how-to-write-documentation/INDEX.md) | 39 | Structure, Markdown, links, examples, re-exports and `#[doc]` attributes |
| [Command-line arguments](command-line-arguments/INDEX.md), [deprecated passes](deprecated-features.md) | 17 | Output, dependencies, doctests, themes and injected HTML |
| [Reading and searching the output](how-to-read-rustdoc-output/INDEX.md) | 8 | Moving through a generated page, its settings, and searching by name or type signature |
| [Lints](rustdoc-specific-lints/INDEX.md) | 14 | Checks for links, code blocks, HTML tags and missing documentation |
| [Advanced features](advanced-features/INDEX.md), [scraped examples](scraped-examples.md) | 5 | Items of other platforms, a type's `repr`, search aliases, and real calls taken from `examples/` |
| [Unstable features](unstable-features/INDEX.md) | 32 | `#[doc(cfg)]`, JSON output, coverage and other nightly options |
| [Further reading](references.md) | 1 | API guidelines, documentation RFCs and the issue tracker |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/rustdoc/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
