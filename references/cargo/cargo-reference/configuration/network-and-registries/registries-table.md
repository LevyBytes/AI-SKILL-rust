# `[registries]`: named registries and crates.io's protocol

The `[registries]` table is used for specifying additional [registries](../../registries/using-an-alternate-registry.md). It
consists of a sub-table for each named registry.

## `registries.<name>.index`

* Type: string (url)
* Default: none
* Environment: `CARGO_REGISTRIES_<name>_INDEX`

Specifies the URL of the index for the registry.

## `registries.<name>.token`

* Type: string
* Default: none
* Environment: `CARGO_REGISTRIES_<name>_TOKEN`

Specifies the authentication token for the given registry. This value should
only appear in the [credentials](credentials-file.md) file. This is used for registry
commands like [`cargo publish`](../../../cargo-commands/publishing-commands/cargo-publish/cargo-publish-description.md) that require authentication.

Can be overridden with the `--token` command-line option.

## `registries.<name>.credential-provider`

* Type: string or array of path and arguments
* Default: none
* Environment: `CARGO_REGISTRIES_<name>_CREDENTIAL_PROVIDER`

Specifies the credential provider for the given registry. If not set, the
providers in [`registry.global-credential-providers`](registry-table.md#registryglobal-credential-providers)
will be used.

If specified as a string, path and arguments will be split on spaces. For
paths or arguments that contain spaces, use an array.

If the value exists in the [`[credential-alias]`](credential-alias.md) table, the alias will be used.

See [Registry Authentication](../../registries/authentication/choosing-credential-providers.md) for more information.

## `registries.<name>.min-publish-age`

* Type: string
* Default: [`registry.global-min-publish-age`](registry-table.md#registryglobal-min-publish-age)
* Environment: `CARGO_REGISTRIES_<name>_MIN_PUBLISH_AGE`

Specifies the minimum timespan since a version's `pubtime` that may be
considered for [`resolver.incompatible-publish-age`](../resolver.md#resolverincompatible-publish-age) for packages from this
registry. If not set, [`registry.global-min-publish-age`](registry-table.md#registryglobal-min-publish-age) will be used.

Will be ignored if the registry does not support this.

It supports the following values:

- An integer followed by "seconds", "minutes", "hours", "days", "weeks", or "months"
- `"0"` to allow all packages

Generally, `"0"`, `"N days"`, and `"N weeks"` will be used.

> **MSRV:** Respected as of 1.100+

## `registries.crates-io.protocol`

* Type: string
* Default: `"sparse"`
* Environment: `CARGO_REGISTRIES_CRATES_IO_PROTOCOL`

Specifies the protocol used to access crates.io. Allowed values are `git` or `sparse`.

`git` causes Cargo to clone the entire index of all packages ever published to [crates.io](https://crates.io/) from <https://github.com/rust-lang/crates.io-index/>.
This can have performance implications due to the size of the index.
`sparse` is a newer protocol which uses HTTPS to download only what is necessary from <https://index.crates.io/>.
This can result in a significant performance improvement for resolving new dependencies in most situations.

More information about registry protocols may be found in the [Registries chapter](../../registries/using-an-alternate-registry.md).

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#registries).
