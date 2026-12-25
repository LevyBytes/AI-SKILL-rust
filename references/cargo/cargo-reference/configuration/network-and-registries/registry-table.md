# `[registry]`: default registry and global credential providers

The `[registry]` table controls the default registry used when one is not
specified.

## `registry.index`

This value is no longer accepted and should not be used.

## `registry.default`

* Type: string
* Default: `"crates-io"`
* Environment: `CARGO_REGISTRY_DEFAULT`

The name of the registry (from the [`registries` table](registries-table.md)) to use
by default for registry commands like [`cargo publish`](../../../cargo-commands/publishing-commands/cargo-publish/cargo-publish-description.md).

Can be overridden with the `--registry` command-line option.

## `registry.credential-provider`

* Type: string or array of path and arguments
* Default: none
* Environment: `CARGO_REGISTRY_CREDENTIAL_PROVIDER`

Specifies the credential provider for [crates.io](https://crates.io/). If not set, the
providers in [`registry.global-credential-providers`](#registryglobal-credential-providers)
will be used.

If specified as a string, path and arguments will be split on spaces. For
paths or arguments that contain spaces, use an array.

If the value exists in the `[credential-alias]` table, the alias will be used.

See [Registry Authentication](../../registries/authentication/choosing-credential-providers.md) for more information.

## `registry.token`

* Type: string
* Default: none
* Environment: `CARGO_REGISTRY_TOKEN`

Specifies the authentication token for [crates.io](https://crates.io/). This value should only
appear in the [credentials](credentials-file.md) file. This is used for registry
commands like [`cargo publish`](../../../cargo-commands/publishing-commands/cargo-publish/cargo-publish-description.md) that require authentication.

Can be overridden with the `--token` command-line option.

## `registry.global-credential-providers`

* Type: array
* Default: `["cargo:token"]`
* Environment: `CARGO_REGISTRY_GLOBAL_CREDENTIAL_PROVIDERS`

Specifies the list of global credential providers. If credential provider is not set
for a specific registry using `registries.<name>.credential-provider`, Cargo will use
the credential providers in this list. Providers toward the end of the list have precedence.

Path and arguments are split on spaces. If the path or arguments contains spaces, the credential
provider should be defined in the [`[credential-alias]`](credential-alias.md) table and
referenced here by its alias.

See [Registry Authentication](../../registries/authentication/choosing-credential-providers.md) for more information.

## `registry.global-min-publish-age`

* Type: string
* Default: `"0"`
* Environment: `CARGO_REGISTRY_GLOBAL_MIN_PUBLISH_AGE`

Specifies the global minimum timespan since a version's `pubtime` that it may
be considered for [`resolver.incompatible-publish-age`](../resolver.md#resolverincompatible-publish-age) for packages.
If `min-publish-age` is not set for a specific registry using
`registries.<name>.min-publish-age`, Cargo will use this minimum publish age.

It supports the following values:

- An integer followed by "seconds", "minutes", "hours", "days", "weeks", or "months"
- `"0"` to allow all packages

Generally, `"0"`, `"N days"`, and `"N weeks"` will be used.

> **MSRV:** Respected as of 1.100+

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#registry).
