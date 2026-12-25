# `[doc]` table: `doc.browser`

The `[doc]` table defines options for the [`cargo doc`](../../cargo-commands/build-commands/cargo-doc/cargo-doc-description.md) command.

## `doc.browser`

* Type: string or array of strings ([program path with args](paths-and-executables-in-values.md#executable-paths-with-arguments))
* Default: `BROWSER` environment variable, or, if that is missing,
  opening the link in a system specific way

This option sets the browser to be used by [`cargo doc`](../../cargo-commands/build-commands/cargo-doc/cargo-doc-description.md), overriding the
`BROWSER` environment variable when opening documentation with the `--open`
option.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#doc).
