# `cargo vendor` command with `--sync`, `--no-delete`, `--respect-source-config` and `--versioned-dirs`

## NAME

cargo-vendor --- Vendor all dependencies locally

## SYNOPSIS

`cargo vendor` [_options_] [_path_]

## DESCRIPTION

This cargo subcommand will vendor all crates.io and git dependencies for a
project into the specified directory at `<path>`. After this command completes
the vendor directory specified by `<path>` will contain all remote sources from
dependencies specified. Additional manifests beyond the default one can be
specified with the `-s` option.

The configuration necessary to use the vendored sources would be printed to
stdout after `cargo vendor` completes the vendoring process.
You will need to add or redirect it to your Cargo configuration file,
which is usually `.cargo/config.toml` locally for the current package.

Cargo treats vendored sources as read-only as it does to registry and git sources.
If you intend to modify a crate from a remote source,
use `[patch]` or a `path` dependency pointing to a local copy of that crate.
Cargo will then correctly handle the crate on incremental rebuilds,
as it knows that it is no longer a read-only dependency.

## Vendor Options

**`-s` *manifest***, **`--sync` *manifest***

Specify an extra `Cargo.toml` manifest to workspaces which should also be
vendored and synced to the output. May be specified multiple times.

**`--no-delete`**

Don’t delete the “vendor” directory when vendoring, but rather keep all
existing contents of the vendor directory

**`--respect-source-config`**

Instead of ignoring `[source]` configuration by default in `.cargo/config.toml`,
read it and use it when downloading crates.

**`--versioned-dirs`**

Normally versions are only added to disambiguate multiple versions of the
same package. This option causes all directories in the “vendor” directory
to be versioned, which makes it easier to track the history of vendored
packages over time, and can help with the performance of re-vendoring when
only a subset of the packages have changed.

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Vendor all dependencies into a local "vendor" folder

   ```
   cargo vendor
   ```

2. Vendor all dependencies into a local "third-party/vendor" folder

   ```
   cargo vendor third-party/vendor
   ```

3. Vendor the current workspace as well as another to "vendor"

   ```
   cargo vendor -s ../path/to/Cargo.toml
   ```

4. Vendor and redirect the necessary vendor configs to a config file.

   ```
   cargo vendor > path/to/my/cargo/config.toml
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md)

Source: [`cargo-vendor`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-vendor.html).
