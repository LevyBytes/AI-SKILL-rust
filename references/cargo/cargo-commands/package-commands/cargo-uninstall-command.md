# `cargo uninstall` command with `--package`, `--bin` and `--root`

## NAME

cargo-uninstall --- Remove a Rust binary

## SYNOPSIS

`cargo uninstall` [_options_] [_spec_...]

## DESCRIPTION

This command removes a package installed with [cargo-install(1)](cargo-install-description.md). The _spec_
argument is a package ID specification of the package to remove (see
[cargo-pkgid(1)](../manifest-commands/cargo-pkgid-command.md)).

By default all binaries are removed for a crate but the `--bin` and
`--example` flags can be used to only remove particular binaries.

The installation root is determined, in order of precedence:

- `--root` option
- `CARGO_INSTALL_ROOT` environment variable
- `install.root` Cargo [config value](../../cargo-reference/configuration/config-files-and-precedence.md)
- `CARGO_HOME` environment variable
- `$HOME/.cargo`

## OPTIONS

### Uninstall Options

**`-p`**, **`--package` *spec*…**

Package to uninstall.

**`--bin` *name*…**

Only uninstall the binary *name*.

**`--root` *dir***

Directory to uninstall packages from.

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Uninstall a previously installed package.

   ```
   cargo uninstall ripgrep
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-install(1)](cargo-install-description.md)

Source: [`cargo-uninstall`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-uninstall.html).
