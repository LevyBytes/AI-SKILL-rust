# `cargo fetch` command with `--target`

## NAME

cargo-fetch --- Fetch dependencies of a package from the network

## SYNOPSIS

`cargo fetch` [_options_]

## DESCRIPTION

If a `Cargo.lock` file is available, this command will ensure that all of the
git dependencies and/or registry dependencies are downloaded and locally
available. Subsequent Cargo commands will be able to run offline after a `cargo fetch` unless the lock file changes.

If the lock file is not available, then this command will generate the lock
file before fetching the dependencies.

If `--target` is not specified, then all target dependencies are fetched.

## Fetch options

**`--target` *tuple***

Fetch for the specified target architecture. Flag may be specified multiple times. The default is all architectures. The general format of the tuple is
`<arch><sub>-<vendor>-<sys>-<abi>`.

Possible values:

- [Values of `--target`: a supported target, `"host-tuple"` or a custom specification](cargo-clean-command.md#clean-options).

This may also be specified with the `build.target` [config value](../../cargo-reference/configuration/config-files-and-precedence.md).

[Separate artifact directory when `--target` is given](cargo-clean-command.md#clean-options).

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Fetch all dependencies:

   ```
   cargo fetch
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-update(1)](../manifest-commands/cargo-update-command.md), [cargo-generate-lockfile(1)](../manifest-commands/cargo-generate-lockfile-command.md)

Source: [`cargo-fetch`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-fetch.html).
