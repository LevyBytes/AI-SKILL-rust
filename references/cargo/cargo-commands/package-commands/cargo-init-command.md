# `cargo init` command with `--bin`, `--lib`, `--edition`, `--name`, `--vcs` and `--registry`

cargo-init --- Create a new Cargo package in an existing directory

## SYNOPSIS

`cargo init` [_options_] [_path_]

## DESCRIPTION

This command will create a new Cargo manifest in the current directory. Give a
path as an argument to create in the given directory.

If there are typically-named Rust source files already in the directory, those
will be used. If not, then a sample `src/main.rs` file will be created, or
`src/lib.rs` if `--lib` is passed.

If the directory is not already in a VCS repository, then a new repository
is created (see `--vcs` below).

See [cargo-new(1)](cargo-new-command.md) for a similar command which will create a new package in
a new directory.

## Init Options

**`--bin`**

Create a package with a binary target (`src/main.rs`).
This is the default behavior.

**`--lib`**

Create a package with a library target (`src/lib.rs`).

**`--edition` *edition***

Specify the Rust edition to use. Default is 2024.
Possible values: 2015, 2018, 2021, 2024

**`--name` *name***

Set the package name. Defaults to the directory name.

**`--vcs` *vcs***

Initialize a new VCS repository for the given version control system (git,
hg, pijul, or fossil) or do not initialize any version control at all
(none). If not specified, defaults to `git` or the configuration value
`cargo-new.vcs`, or `none` if already inside a VCS repository.

**`--registry` *registry***

This sets the `publish` field in `Cargo.toml` to the given registry name
which will restrict publishing only to that registry.

Registry names are defined in [Cargo config files](../../cargo-reference/configuration/config-files-and-precedence.md).
If not specified, the default registry defined by the `registry.default`
config key is used. If the default registry is not set and `--registry` is not
used, the `publish` field will not be set which means that publishing will not
be restricted.

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Create a binary Cargo package in the current directory:

   ```
   cargo init
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-new(1)](cargo-new-command.md)

Source: [`cargo-init`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-init.html).
