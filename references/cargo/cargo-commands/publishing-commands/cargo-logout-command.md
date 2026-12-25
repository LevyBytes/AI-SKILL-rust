# `cargo logout` command: synopsis, description and examples

## NAME

cargo-logout --- Remove an API token from the registry locally

## SYNOPSIS

`cargo logout` [_options_]

## DESCRIPTION

This command will run a credential provider to remove a saved token.

For the default `cargo:token` credential provider, credentials are stored
in `$CARGO_HOME/credentials.toml` where `$CARGO_HOME` defaults to `.cargo`
in your home directory.

If a registry has a credential-provider specified, it will be used. Otherwise,
the providers from the config value `registry.global-credential-providers` will
be attempted, starting from the end of the list.

If `--registry` is not specified, then the credentials for the default
registry will be removed (configured by
[`registry.default`](../../cargo-reference/configuration/network-and-registries/registry-table.md#registrydefault), which defaults
to <https://crates.io/>).

This will not revoke the token on the server. If you need to revoke the token,
visit the registry website and follow its instructions (see
<https://crates.io/me> to revoke the token for <https://crates.io/>).

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Remove the default registry token:

   ```
   cargo logout
   ```

2. Remove the token for a specific registry:

   ```
   cargo logout --registry my-registry
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-login(1)](cargo-login-command.md)

Source: [`cargo-logout`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-logout.html).
