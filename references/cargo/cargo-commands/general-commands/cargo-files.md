# `cargo`: files under `~/.cargo` and `CARGO_HOME`

`~/.cargo/`\
    Default location for Cargo's "home" directory where it
stores various files. The location can be changed with the `CARGO_HOME`
environment variable.

`$CARGO_HOME/bin/`\
    Binaries installed by [cargo-install(1)](../package-commands/cargo-install-description.md) will be located here. If using
[rustup](https://rust-lang.github.io/rustup/), executables distributed with Rust are also located here.

`$CARGO_HOME/config.toml`\
    The global configuration file. See [the reference](../../cargo-reference/configuration/config-files-and-precedence.md)
for more information about configuration files.

`.cargo/config.toml`\
    Cargo automatically searches for a file named `.cargo/config.toml` in the
current directory, and all parent directories. These configuration files
will be merged with the global configuration file.

`$CARGO_HOME/credentials.toml`\
    Private authentication information for logging in to a registry.

`$CARGO_HOME/registry/`\
    This directory contains cached downloads of the registry index and any
downloaded dependencies.

`$CARGO_HOME/git/`\
    This directory contains cached downloads of git dependencies.

Please note that the internal structure of the `$CARGO_HOME` directory is not
stable yet and may be subject to change.

Source: [`cargo`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo.html#files).
