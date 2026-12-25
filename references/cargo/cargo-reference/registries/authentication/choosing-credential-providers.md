# Registry authentication: recommended configuration of credential providers

## Registry Authentication

Cargo authenticates to registries with credential providers. These
credential providers are external executables or built-in providers that Cargo
uses to store and retrieve credentials.

Using alternative registries with authentication *requires* a credential provider to be configured
to avoid unknowingly storing unencrypted credentials on disk. For historical reasons, public
(non-authenticated) registries do not require credential provider configuration, and the `cargo:token`
provider is used if no providers are configured.

Cargo also includes platform-specific providers that use the operating system to securely store
tokens. The `cargo:token` provider is also included which stores credentials in unencrypted plain
text in the [credentials](../../configuration/network-and-registries/credentials-file.md) file.

## Recommended configuration

It's recommended to configure a global credential provider list in `$CARGO_HOME/config.toml`
which defaults to:

* Windows: `%USERPROFILE%\.cargo\config.toml`
* Unix: `~/.cargo/config.toml`

This recommended configuration uses the operating system provider, with a fallback to `cargo:token`
to look in Cargo's [credentials](../../configuration/network-and-registries/credentials-file.md) file or environment variables:

```toml
# ~/.cargo/config.toml
[registry]
global-credential-providers = ["cargo:token", "cargo:libsecret", "cargo:macos-keychain", "cargo:wincred"]
```

*Note that later entries have higher precedence.
See [`registry.global-credential-providers`](../../configuration/network-and-registries/registry-table.md#registryglobal-credential-providers)
for more details.*

Some private registries may also recommend a registry-specific credential-provider. Check your
registry's documentation to see if this is the case.

Source: [`registry-authentication`](https://doc.rust-lang.org/1.100.1/cargo/reference/registry-authentication.html).
