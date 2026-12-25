# Credential plugins such as `cargo-credential-1password`

For credential provider plugins that follow Cargo's [credential provider protocol](provider-protocol.md),
the configuration value should be a string with the path to the executable (or the executable name if on the `PATH`).

For example, to install [cargo-credential-1password](https://crates.io/crates/cargo-credential-1password)
from crates.io do the following:

Install the provider with `cargo install cargo-credential-1password`

In the config, add to (or create) `registry.global-credential-providers`:

```toml
[registry]
global-credential-providers = ["cargo:token", "cargo-credential-1password --account my.1password.com"]
```

The values in `global-credential-providers` are split on spaces into path and command-line arguments. To
define a global credential provider where the path or arguments contain spaces, use
the [`[credential-alias]` table](../../configuration/network-and-registries/credential-alias.md).

Source: [`registry-authentication`](https://doc.rust-lang.org/1.100.1/cargo/reference/registry-authentication.html#credential-plugins).
