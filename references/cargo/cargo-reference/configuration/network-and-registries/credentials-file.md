# Credentials: the `credentials.toml` file

Configuration values with sensitive information are stored in the
`$CARGO_HOME/credentials.toml` file. This file is automatically created and updated
by [`cargo login`](../../../cargo-commands/publishing-commands/cargo-login-command.md) and [`cargo logout`](../../../cargo-commands/publishing-commands/cargo-logout-command.md) when using the [`cargo:token`](../../registries/authentication/built-in-providers.md#cargotoken) credential provider.

Tokens are used by some Cargo commands such as [`cargo publish`](../../../cargo-commands/publishing-commands/cargo-publish/cargo-publish-description.md) for
authenticating with remote registries. Care should be taken to protect the
tokens and to keep them secret.

It follows the same format as Cargo config files.

```toml
[registry]
token = "…"   # Access token for crates.io

[registries.<name>]
token = "…"   # Access token for the named registry
```

As with most other config values, tokens may be specified with environment
variables. The token for [crates.io](https://crates.io/) may be specified with the
`CARGO_REGISTRY_TOKEN` environment variable. Tokens for other registries may
be specified with environment variables of the form
`CARGO_REGISTRIES_<name>_TOKEN` where `<name>` is the name of the registry in
all capital letters.

> [!NOTE]
> Cargo also reads and writes credential files without the `.toml`
> extension, such as `.cargo/credentials`. Support for the `.toml` extension
> was added in version 1.39. In version 1.68, Cargo writes to the file with the
> extension by default. However, for backward compatibility reason, when both
> files exist, Cargo will read and write the file without the extension.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#credentials).
