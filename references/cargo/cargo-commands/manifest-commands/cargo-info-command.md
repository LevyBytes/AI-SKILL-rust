# `cargo info` command: synopsis, description and examples

## NAME

cargo-info --- Display information about a package.

## SYNOPSIS

`cargo info` [_options_] _spec_

## DESCRIPTION

This command displays information about a package. It fetches data from the package's Cargo.toml file
and presents it in a human-readable format.

## Info Options

**_spec_**

Fetch information about the specified package. The *spec* can be a package ID, see [cargo-pkgid(1)](cargo-pkgid-command.md) for the SPEC
format.
If the specified package is part of the current workspace, information from the local Cargo.toml file will be displayed.
If the `Cargo.lock` file does not exist, it will be created. If no version is specified, the appropriate version will be
selected based on the Minimum Supported Rust Version (MSRV).

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Inspect the `serde` package from crates.io:

   ```
    cargo info serde
   ```
2. Inspect the `serde` package with version `1.0.0`:

   ```
    cargo info serde@1.0.0
   ```
3. Inspect the `serde` package from the local registry:

   ```
    cargo info serde --registry my-registry
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-search(1)](../package-commands/cargo-search-command.md)

Source: [`cargo-info`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-info.html).
