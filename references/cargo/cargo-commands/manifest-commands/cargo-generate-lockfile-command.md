# `cargo generate-lockfile` command with `--publish-time`

## NAME

cargo-generate-lockfile --- Generate the lockfile for a package

## SYNOPSIS

`cargo generate-lockfile` [_options_]

## DESCRIPTION

This command will create the `Cargo.lock` lockfile for the current package or
workspace. If the lockfile already exists, it will be rebuilt with the latest
available version of every package.

See also [cargo-update(1)](cargo-update-command.md) which is also capable of creating a `Cargo.lock`
lockfile and has more options for controlling update behavior.

## Manifest Options

**`--publish-time` *yyyy-mm-ddThh:mm:ssZ***

Latest publish time allowed for registry packages (Unstable)

This is a best-effort filter on allowed packages, including:

- packages from unsupported registries are always accepted
- only the current yank state is respected, not the state as of `--publish-time`
- precision of the publish time

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Create or update the lockfile for the current package or workspace:

   ```
   cargo generate-lockfile
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-update(1)](cargo-update-command.md)

Source: [`cargo-generate-lockfile`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-generate-lockfile.html).
