# Rustdoc development

- Open when starting on `librustdoc` and asking how it drives `rustc` and which two steps turn a crate into documentation. [Rustdoc overview: from compiler internals to pages](rustdoc-overview.md).
- Open when looking up the `./x` commands for a local `rustdoc`, its generated docs, JavaScript checks and test suites. [Rustdoc cheat sheet: building, running and testing](build-and-test-cheat-sheet.md).
- Open when locating the source files for HTML printing, cleaned types, doctests, Markdown or the frontend scripts. [Code structure of `src/librustdoc`](code-structure.md).
- Open when a `rustdoc` change relies on a browser feature or on type-checked bodies and must work within what is supported. [Rustdoc constraints: no JavaScript, `file:///` pages and unchecked function bodies](browser-and-type-check-constraints.md).
- Open when documentation of several crates shares one directory and `search-index` or `implementors` files are updated. [Multiple runs, same output directory: cross-crate files](multiple-runs-same-output-directory.md).
- Open when judging who is affected by a `rustdoc` change and how soon it reaches published documentation. [Use cases: standard library docs, docs.rs, local and self-hosted docs](where-rustdoc-output-is-used.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
