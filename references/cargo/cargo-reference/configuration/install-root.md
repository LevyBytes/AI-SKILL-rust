# `[install]` table: `install.root`

The `[install]` table defines defaults for the [`cargo install`](../../cargo-commands/package-commands/cargo-install-description.md) command.

## `install.root`

* Type: string (path)
* Default: Cargo's home directory
* Environment: `CARGO_INSTALL_ROOT`

Sets the path to the root directory for installing executables for [`cargo install`](../../cargo-commands/package-commands/cargo-install-description.md). Executables go into a `bin` directory underneath the root.

To track information of installed executables, some extra files, such as
`.crates.toml` and `.crates2.json`, are also created under this root.

The default if not specified is Cargo's home directory (default `.cargo` in
your home directory).

Can be overridden with the `--root` command-line option.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#install).
