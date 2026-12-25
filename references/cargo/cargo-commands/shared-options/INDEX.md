# Options shared by Cargo commands

- Open when a Cargo command must fail in CI if `Cargo.lock` is out of date, work without network access, read a `Cargo.toml` in another directory or accept packages for a newer compiler. [Cargo options for the lockfile, the network and the manifest: `--locked`, `--offline`, `--frozen`, `--manifest-path` and `--ignore-rust-version`](lockfile-network-and-manifest-options.md).
- Open when a Cargo command should turn on optional code, name features of a workspace member as `package-name/feature-name`, or leave out the `default` set. [Cargo feature selection: `--features`, `--all-features` and `--no-default-features`](feature-selection.md).
- Open when a Cargo command in a workspace covers other packages than expected, or should leave some of them out. [Cargo package selection: the default packages, `--exclude` and `--all`](package-selection.md).
- Open when limiting how many crates compile at once, measuring how long each crate takes, or writing build files outside the workspace's `target` directory. [Cargo options for a build: `--jobs`, `--timings` and `--target-dir`](jobs-timings-and-target-directory.md).
- Open when a Cargo command should use a registry other than crates.io, by its configured name or by the address of its index. [Cargo options that choose a registry: `--registry` and `--index`](registry-options.md).
- Open when what a Cargo command prints should be quieter, more detailed, uncolored or readable by another tool as JSON. [Cargo options for output: `--verbose`, `--quiet`, `--color` and `--message-format`](display-options.md).
- Open when running a Cargo command with another rustup toolchain, from another directory, with a configuration value overridden or with unstable features. [Cargo common options: `+toolchain`, `--config`, `-C`, `--help` and `-Z`](toolchain-config-and-directory-options.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
