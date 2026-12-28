# Source provenance

This skill copies the official documentation of Rust 1.100.1 and arranges it for coding agents. The files in `scripts/` and the pages in [`project-scripts`](project-scripts/INDEX.md) are the skill's own. It is not a product of the Rust project, and the Rust project does not endorse it.

- Release: Rust 1.100.1, commit [`20ddd01716a87c0fcf06ae4752d85a4abc15bcdf`](https://github.com/rust-lang/rust/tree/20ddd01716a87c0fcf06ae4752d85a4abc15bcdf).
- Archive: `rustc-1.100.1-src.tar.xz` from `static.rust-lang.org`, checked against its published SHA-256.
- License: Apache-2.0 or MIT at the user's option, used here under Apache-2.0, except the prose of The Embedded Rust Book, which is [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). See `NOTICE` and `LICENSE-APACHE`.

## Books kept in their own repositories

| Source | Commit | Path in the release | Area |
| --- | --- | --- | --- |
| The Rust Programming Language | [`1500248d8f23`](https://github.com/rust-lang/book/tree/1500248d8f230566e4ec9f27fcbb8fe9e2898ab1) | `src/doc/book` | [`book`](book/INDEX.md) |
| Rust by Example | [`15308f3e9518`](https://github.com/rust-lang/rust-by-example/tree/15308f3e951814ef3475d2b58f48276e6b17b9af) | `src/doc/rust-by-example` | [`by-example`](by-example/INDEX.md) |
| The Rust Reference | [`e24eecf97b0c`](https://github.com/rust-lang/reference/tree/e24eecf97b0c9a6dbac67191098204dc8a190aaa) | `src/doc/reference` | [`language`](language/INDEX.md) |
| The Rustonomicon | [`5791ca9f5d67`](https://github.com/rust-lang/nomicon/tree/5791ca9f5d671328af7a8fe87b42ca90c7211d28) | `src/doc/nomicon` | [`unsafe-rust`](unsafe-rust/INDEX.md) |
| The Rust Edition Guide | [`ab8544aeed7b`](https://github.com/rust-lang/edition-guide/tree/ab8544aeed7b792984366aa122ac19bd47ad9a2f) | `src/doc/edition-guide` | [`editions`](editions/INDEX.md) |
| The Embedded Rust Book | [`0789b0f29e73`](https://github.com/rust-embedded/book/tree/0789b0f29e73ecb91213cac10ad0eec1b9333770) | `src/doc/embedded-book` | [`embedded`](embedded/INDEX.md) |
| The Cargo Book and changelog | [`3acc79c0c841`](https://github.com/rust-lang/cargo/tree/3acc79c0c841844675bc53a605922dbfc441e750) | `src/tools/cargo` | [`cargo`](cargo/INDEX.md) |

## Sources in the main repository

| Source | Path in the release | Area |
| --- | --- | --- |
| Clippy documentation | `src/tools/clippy/book` | [`clippy`](clippy/INDEX.md) |
| The rustc Book | `src/doc/rustc` | [`compiler`](compiler/INDEX.md) |
| The rustdoc Book | `src/doc/rustdoc` | [`rustdoc`](rustdoc/INDEX.md) |
| The Rust Style Guide | `src/doc/style-guide` | [`style`](style/INDEX.md) |
| The Unstable Book | `src/doc/unstable-book` | [`unstable-features`](unstable-features/INDEX.md) |
| Rust Compiler Development Guide | `src/doc/rustc-dev-guide` | [`compiler-development`](compiler-development/INDEX.md) |
| Error code explanations | `compiler/rustc_error_codes/src/error_codes` | [`error-codes`](error-codes/INDEX.md) |
| Release notes | `RELEASES.md` | [`releases`](releases/INDEX.md) |
| Library doc comments | `library` | [`std`](std/INDEX.md) |
| Library doc comments | `library/core` | [`core`](core/INDEX.md) |
| Library doc comments | `library/alloc` | [`alloc`](alloc/INDEX.md) |
| Library doc comments | `library/proc_macro, library/test` | [`compiler-crates`](compiler-crates/INDEX.md) |

## How the material was copied

- Book pages come from the Markdown sources with the includes filled in as mdBook fills them. Setup lines that the published books hide are kept and start with `# `, except where they would make an example longer than 40 lines.
- API pages come from `rustdoc` output for the same sources, built for `x86_64-pc-windows-msvc`: declarations, stability, doc comments, methods and implementation headers. Members that `rustdoc` leaves out of that output, such as `slice::sort`, take their signature from the official page and their text from the source comment.
- Lint pages, unstable-feature entries and the lint group table are generated upstream from the compiler's source; they were generated the same way here. Clippy's lint pages come from the lint declarations in its source, as the lint list the Rust project publishes does.
- Every page's last line links its upstream file or official page.
- After the build, each paragraph, list item, table cell, heading and code block of the books, error codes and release notes was compared with the pages here, and so was each documentation block of the official `core`, `alloc`, `std`, `proc_macro` and `test` pages.

## What was changed

- The text is divided into one file for each topic or subtopic, at most 100 lines long, at its own headings, between complete paragraphs or between items, and each file carries a title. Heading levels follow the new page.
- A section that spans several pages gives its heading to the title of the first one. Headings without text below them are left out, a chapter opening of a sentence or two stands in the index of its folder, and short sections that answer one question share a file.
- Links lead to the matching page of this skill, or to the `1.100.1` address on `doc.rust-lang.org` where the skill has no such page.
- Examples longer than 40 lines are separate files under `assets/`, with hidden setup lines shown. Examples without a language label carry `rust`, the label `rustdoc` assumes.
- Em dashes outside code are written as hyphens. HTML used only for presentation is written as Markdown.
- Two long alphabetical tables, the Tier 3 targets and the compiler glossary, are grouped by subject with every row kept. Error codes, lints and unstable features are grouped by subject.
- Methods of a type and vendor intrinsics are filed by what they do. Close variants of one operation share a file when they fit.
- The deprecated `MIN` and `MAX` constants of the twelve integer modules share one page, and a blanket implementation is described once, with its trait.
- The library source writes the methods of the integer types, the float types, `NonZero`, `Wrapping`, `Saturating` and the atomic integers once and has the compiler repeat them for every type. Here each method has one page, written out for one type; text or code that differs for a type stands under a line that names the type.
- A passage of 25 or more words that the official pages repeat on three or more pages stands on one page, and the others link to it under a title that says what it covers.
- The page of the `text_direction_codepoint_in_comment` lint has a note that names the replacement character in its compiler output. Step numbers in front of nine headings are left out.
- Unstable features that upstream documents with a name and tracking issue only are rows of a table; for library features the table adds the items each one gates.
- Vendor intrinsics appear in doc-comment form, several to a block, grouped by instruction set and operation.

## What is not included

- Old-edition redirect pages, the Reference's generated test summary, lists of implementors, and blanket and automatic trait implementations.
- Documentation of private items.
- The Rust and Cargo logos.

Rust and Cargo are trademarks of the Rust Foundation; no trademark license or affiliation is claimed.
