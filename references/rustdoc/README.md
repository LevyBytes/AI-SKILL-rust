# The rustdoc Book: doc comments, doctests and intra-doc links

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 120 reference pages. It covers what to document, the `#[doc]` attribute, doctests, linking by name, rustdoc lints, search, and stable and unstable options. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [First steps with rustdoc](what-is-rustdoc/INDEX.md) | Running `rustdoc` or `cargo doc` for the first time, on a crate or a Markdown file. 4 pages. |
| [Command-line arguments](command-line-arguments/INDEX.md) | Looking up a stable `rustdoc` flag: output, dependencies, doctests, themes or injected HTML. 16 pages. |
| [Reading and searching rustdoc output](how-to-read-rustdoc-output/INDEX.md) | Navigating a generated page, changing its settings or searching by name or type signature. 8 pages. |
| [Writing documentation](how-to-write-documentation/INDEX.md) | Writing doc comments: structure, Markdown, links, examples, re-exports and `#[doc]` attributes. 39 pages. |
| [Rustdoc's own lints](rustdoc-specific-lints/INDEX.md) | Rustdoc warns about a link, code block, HTML tag or missing documentation, or such a check should be enabled. 14 pages. |
| [Advanced features](advanced-features/INDEX.md) | Documenting items of other platforms, showing a type's `repr`, or making docs easier to search. 4 pages. |
| [Unstable features](unstable-features/INDEX.md) | Using nightly-only rustdoc: `#[doc(cfg)]`, JSON output, coverage or another `-Z unstable-options` flag. 32 pages. |

## When agents load this subskill

Open when writing doc comments, doctests or intra-doc links, or when running `rustdoc`.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/rustdoc/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
