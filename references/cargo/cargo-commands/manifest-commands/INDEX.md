# Cargo manifest commands

- Open when adding a dependency to `Cargo.toml` or changing one: its source, table, features or name. [`cargo add` command](cargo-add/INDEX.md).
- Open when deleting a crate from `Cargo.toml` on the command line, from the normal, development, build or platform tables. [`cargo remove` command with `--dev`, `--build`, `--target`, `--dry-run` and `--package`](cargo-remove-command.md).
- Open when moving the versions in `Cargo.lock` forward, for everything or for one crate, without editing the manifest. [`cargo update` command with `--recursive`, `--precise`, `--workspace` and `--dry-run`](cargo-update-command.md).
- Open when finding out why a crate or feature is in the dependency graph, or which crates come in several versions. [`cargo tree` command](cargo-tree/INDEX.md).
- Open when looking at a crate, or at one version of it, in the terminal before depending on it. [`cargo info` command: synopsis, description and examples](cargo-info-command.md).
- Open when creating `Cargo.lock` or rebuilding it with the latest version of every package, or leaving out crates published after a date. [`cargo generate-lockfile` command with `--publish-time`](cargo-generate-lockfile-command.md).
- Open when copying all crates.io and Git dependencies into a local folder and pointing Cargo's configuration at it. [`cargo vendor` command with `--sync`, `--no-delete`, `--respect-source-config` and `--versioned-dirs`](cargo-vendor-command.md).
- Open when a tool needs the workspace members and resolved dependencies of a package as JSON on stdout. [`cargo metadata` command with `--no-deps`, `--format-version` and `--filter-platform`](cargo-metadata-command.md).
- Open when writing or reading a SPEC such as `bitflags@1.0.4` for a `-p` flag, or resolving an ambiguous package name. [`cargo pkgid` command: synopsis, description and examples](cargo-pkgid-command.md).
- Open when giving `cargo remove`, `cargo update`, `cargo info`, `cargo generate-lockfile`, `cargo vendor`, `cargo metadata`, `cargo pkgid` and `cargo locate-project` an option that means the same for other commands, such as `--color` and `--config`. [Options shared by Cargo commands](../shared-options/INDEX.md).
- Open when a script needs the path of the `Cargo.toml` that applies to the current directory, or of the workspace root's, or it needs plain text in place of JSON. [`cargo locate-project` command with `--workspace` and `--message-format`](cargo-locate-project-command.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`manifest-commands`](https://doc.rust-lang.org/1.100.1/cargo/commands/manifest-commands.html).
