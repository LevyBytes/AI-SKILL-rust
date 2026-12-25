# Command-line arguments

- Open when asking which flags exist, which release is installed or its commit and LLVM version. [`--help`, `--version` and `--verbose`](help-version-and-verbose.md).
- Open when a build system needs another target folder, only the shared static files, or a dep-info file. [`--out-dir` and `--emit`: where output goes and what is written](out-dir-and-emit.md).
- Open when the docs show the file's name as the title, or the sidebar should print a release number. [`--crate-name` and `--crate-version`](crate-name-and-crate-version.md).
- Open when internal modules and functions should appear in the generated docs, marked with a lock. [`--document-private-items`](document-private-items.md).
- Open when calling rustdoc without Cargo and a crate or the standard library cannot be found. [`--library-path`, `--extern` and `--sysroot`: finding dependencies](library-path-extern-and-sysroot.md).
- Open when documenting code behind a feature or custom condition, or checking the names used in conditions. [`--cfg` and `--check-cfg`](cfg-and-check-cfg.md).
- Open when docs or doctests need a target feature or another compiler code generation setting. [`--codegen`: passing `-C` options to rustc](codegen.md).
- Open when local folder names should not show up in compiler messages and other output. [`--remap-path-prefix`](remap-path-prefix.md).
- Open when code examples should run with filters, from another folder, or under valgrind or an emulator. [Running doctests: `--test`, `--test-args`, `--test-run-directory` and `--test-runtool`](running-doctests.md).
- Open when docs should describe the API as it is on a different triple than the host. [`--target`: documenting for another platform](target.md).
- Open when adding a custom theme file, checking it against `light`, or appending rules to the style sheet. [Themes and styling: `--default-theme`, `--theme`, `--check-theme` and `--extend-css`](themes-and-extra-css.md).
- Open when converting a `.md` file and changing its style sheet, `Run` buttons or table of contents. [Markdown input: `--markdown-css`, `--markdown-playground-url` and `--markdown-no-toc`](rendering-markdown-files.md).
- Open when every page needs an analytics script, a banner or a footer from a file. [`--html-in-header`, `--html-before-content` and `--html-after-content`](inserting-html.md).
- Open when code or examples written for Rust 2018 or later fail to parse when rustdoc is called directly. [`--edition`](edition.md).
- Open when a tool pipes code into rustdoc, or a command line has become too long. [`-` and `@path`: reading source from stdin and flags from a file](stdin-and-argument-files.md).
- Open when an old script customizes passes or sets the input format on the command line, and the effect is unclear. [Deprecated flags: `--passes`, `--no-defaults` and `--input-format`](deprecated-flags.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
