# Rustdoc's own lints

- Open when allowing, warning on or denying one or all of them, or asking why a lint has no effect in `rustc`. [Setting the level of `rustdoc::` lints](setting-rustdoc-lint-levels.md).
- Open when a link such as `[Nonexistent]` cannot be resolved or is ambiguous. [`broken_intra_doc_links`](broken-intra-doc-links.md).
- Open when public documentation points to an item that readers cannot see. [`private_intra_doc_links`](private-intra-doc-links.md).
- Open when public items without a comment should be reported during compilation. [`missing_docs`](missing-docs.md).
- Open when a library has no introduction at its root. [`missing_crate_level_docs`](missing-crate-level-docs.md).
- Open when every documented item should show sample code, on a nightly toolchain. [`missing_doc_code_examples`](missing-doc-code-examples.md).
- Open when an example sits on an item that is not public and may never be shown. [`private_doc_tests`](private-doc-tests.md).
- Open when a doctest marker is mistyped, such as `should-panic` for `should_panic`. [`invalid_codeblock_attributes`](invalid-codeblock-attributes.md).
- Open when a comment contains an unclosed `<h1>` or a closing tag without its start. [`invalid_html_tags`](invalid-html-tags.md).
- Open when an empty block or plain text is treated as Rust and needs `text`. [`invalid_rust_codeblocks`](invalid-rust-codeblocks.md).
- Open when a web address in a comment is not clickable and needs angle brackets. [`bare_urls`](bare-urls.md).
- Open when inline code does not render because one of its marks is missing or stray. [`unescaped_backticks`](unescaped-backticks.md).
- Open when a link repeats a target that rustdoc would find by itself. [`redundant_explicit_links`](redundant-explicit-links.md).
- Open when cells disappear because a `|` inside a row is not escaped. [`invalid_markdown_table`](invalid-markdown-table.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
