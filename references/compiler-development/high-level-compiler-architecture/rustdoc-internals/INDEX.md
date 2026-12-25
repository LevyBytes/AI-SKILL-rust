# Rustdoc internals

- Open when changing the search index format or the matching of names and types in `search.js`. [Rustdoc search](search/INDEX.md).
- Open when writing or fixing a test in `rustdoc-html`, `rustdoc-gui`, `rustdoc-js` or `rustdoc-json`. [Rustdoc test suites](test-suites/INDEX.md).
- Open when asking how `core.rs` and the `clean_*` functions turn HIR and `ty` data into rustdoc's own types. [Rustdoc internals: from crate to clean](from-crate-to-clean.md).
- Open when adding or finding a step such as `collect-intra-doc-links`, `strip-private` or `propagate-doc-cfg`. [Passes between cleaning and rendering](passes.md).
- Open when changing how item pages, static files or `all.html` are rendered. [From clean to HTML: `run_format`, `Context` and templates](from-clean-to-html.md).
- Open when asking how `rustdoc` renders a `.md` file or collects code examples to run. [Other tricks up its sleeve: standalone Markdown files and doctests](markdown-files-and-doctests.md).
- Open when a feature of the generated pages needs local storage and fails when opened from disk. [Testing locally with an HTTP server](testing-locally.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
