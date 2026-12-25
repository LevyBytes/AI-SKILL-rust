# `cargo update` command with `--recursive`, `--precise`, `--workspace` and `--dry-run`

## NAME

cargo-update --- Update dependencies as recorded in the local lock file

## SYNOPSIS

`cargo update` [_options_] _spec_

## DESCRIPTION

This command will update dependencies in the `Cargo.lock` file to the latest
version. If the `Cargo.lock` file does not exist, it will be created with the
latest available versions.

## Update Options

**_spec_…**

Update only the specified packages. This flag may be specified
multiple times. See [cargo-pkgid(1)](cargo-pkgid-command.md) for the SPEC format.

If packages are specified with *spec*, then a conservative update of
the lockfile will be performed. This means that only the dependency specified
by SPEC will be updated. Its transitive dependencies will be updated only if
SPEC cannot be updated without updating dependencies.  All other dependencies
will remain locked at their currently recorded versions.

If *spec* is not specified, all dependencies are updated.

**`--recursive`**

When used with *spec*, dependencies of *spec* are forced to update as well.
Cannot be used with `--precise`.

**`--precise` *precise***

When used with *spec*, allows you to specify a specific version number to set
the package to. If the package comes from a git repository, this can be a git
revision (such as a SHA hash or tag).

While not recommended, you can specify a yanked version of a package.
When possible, try other non-yanked SemVer-compatible versions or seek help
from the maintainers of the package.

A compatible `pre-release` version can also be specified even when the version
requirement in `Cargo.toml` doesn’t contain any pre-release identifier (nightly only).

**`-w`**, **`--workspace`**

Attempt to update only packages defined in the workspace. Other packages
are updated only if they don’t already exist in the lockfile. This
option is useful for updating `Cargo.lock` after you’ve changed version
numbers in `Cargo.toml`.

**`--dry-run`**

Displays what would be updated, but doesn’t actually write the lockfile.

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Update all dependencies in the lockfile:

   ```
   cargo update
   ```

2. Update only specific dependencies:

   ```
   cargo update foo bar
   ```

3. Set a specific dependency to a specific version:

   ```
   cargo update foo --precise 1.2.3
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-generate-lockfile(1)](cargo-generate-lockfile-command.md)

Source: [`cargo-update`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-update.html).
