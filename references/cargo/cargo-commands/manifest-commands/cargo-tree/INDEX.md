# `cargo tree` command

- Open when giving `cargo tree` an option that means the same for other commands, such as `--manifest-path`, `--locked`, `--offline` and `--frozen`. [Options shared by Cargo commands](../../shared-options/INDEX.md).
- Open when reading a printed dependency graph: what `(*)` means, how `-e features` shows enabled features, and how close it is to the real build. [`cargo tree` command: synopsis and description](cargo-tree-description.md).
- Open when finding out why a crate is in the graph, which crates come in several versions, or when limiting the graph by kind, level or platform. [`cargo tree`: tree options `--invert`, `--prune`, `--depth`, `--no-dedupe`, `--duplicates`, `--edges` and `--target`](cargo-tree-invert-edges-and-duplicates.md).
- Open when the graph should start at one workspace member, print as a flat list or in ASCII, or show a license, repository or feature list on each line. [`cargo tree`: packages with `-p` and `--workspace`, and formatting options `--charset`, `--format` and `--prefix`](cargo-tree-formatting-options.md).
- Open when copying a command line for reverse dependencies, duplicate versions, features of one package or a custom output format. [`cargo tree`: examples and exit status](cargo-tree-examples.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
