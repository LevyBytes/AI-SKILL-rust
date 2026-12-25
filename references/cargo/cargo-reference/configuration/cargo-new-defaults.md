# `[cargo-new]` table: `cargo-new.vcs`

The `[cargo-new]` table defines defaults for the [`cargo new`](../../cargo-commands/package-commands/cargo-new-command.md) command.

## `cargo-new.name`

This option is deprecated and unused.

## `cargo-new.email`

This option is deprecated and unused.

## `cargo-new.vcs`

* Type: string
* Default: `"git"` or `"none"`
* Environment: `CARGO_CARGO_NEW_VCS`

Specifies the source control system to use for initializing a new repository.
Valid values are `git`, `hg` (for Mercurial), `pijul`, `fossil` or `none` to
disable this behavior. Defaults to `git`, or `none` if already inside a VCS
repository. Can be overridden with the `--vcs` CLI option.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#cargo-new).
