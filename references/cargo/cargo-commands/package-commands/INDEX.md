# Cargo package commands

- Open when starting a package in a new directory with a sample source file and a version control repository, or making it a library, naming it or skipping Git. [`cargo new` command with `--bin`, `--lib`, `--edition`, `--name`, `--vcs` and `--registry`](cargo-new-command.md).
- Open when turning an existing directory, with or without source files, into a Cargo package, or making it a library, naming it or skipping Git. [`cargo init` command with `--bin`, `--lib`, `--edition`, `--name`, `--vcs` and `--registry`](cargo-init-command.md).
- Open when asking where installed binaries go, when a package is rebuilt, which `Cargo.lock` is used and which configuration files are read. [`cargo install` command: synopsis and description](cargo-install-description.md).
- Open when installing a chosen release, branch or local crate, one program out of several, into another directory, or over an existing copy. [`cargo install`: install options `--version`, `--git`, `--path`, `--bin`, `--root`, `--force` and `--list`](cargo-install-source-and-version-options.md).
- Open when installing a program for another architecture or in debug form, keeping its build files in a chosen directory, or building the rest after one crate fails with `cargo install`. [`cargo install`: compilation options `--target`, `--target-dir`, `--debug`, `--profile` and `--keep-going`](cargo-install-compilation-options.md).
- Open when copying a command line that installs from crates.io or the current directory, or lists what is installed. [`cargo install`: examples and exit status](cargo-install-examples.md).
- Open when giving `cargo new`, `cargo init`, `cargo install`, `cargo search` and `cargo uninstall` an option that means the same for other commands, such as `--color` and `--config`. [Options shared by Cargo commands](../shared-options/INDEX.md).
- Open when looking for a crate by name from the terminal, or asking for more than ten results. [`cargo search` command with `--limit`](cargo-search-command.md).
- Open when deleting a program that `cargo install` put on the machine, or finding the installation root it is removed from. [`cargo uninstall` command with `--package`, `--bin` and `--root`](cargo-uninstall-command.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`package-commands`](https://doc.rust-lang.org/1.100.1/cargo/commands/package-commands.html).
