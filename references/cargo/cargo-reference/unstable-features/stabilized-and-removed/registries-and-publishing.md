# Stabilized registry, credential, offline and publishing features

## Alternate Registries

Support for alternate registries has been stabilized in the 1.34 release.
See the [Registries chapter](../../registries/using-an-alternate-registry.md) for more information about alternate registries.

## sparse-registry

Sparse registry support has been stabilized in the 1.68 release.
See [Registry Protocols](../../registries/registry-protocols.md) for more information.

### `cargo logout`

The [`cargo logout`](../../../cargo-commands/publishing-commands/cargo-logout-command.md) command has been stabilized in the 1.70 release.

## credential-process

The `-Z credential-process` feature has been stabilized in the 1.74 release.

See [Registry Authentication](../../registries/authentication/choosing-credential-providers.md) documentation for details.

## registry-auth

The `-Z registry-auth` feature has been stabilized in the 1.74 release with the additional
requirement that a credential-provider is configured.

See [Registry Authentication](../../registries/authentication/choosing-credential-providers.md) documentation for details.

## asymmetric-token

The `-Z asymmetric-token` flag and `cargo:paseto` credential provider have been removed in 1.100-nightly.
See <https://github.com/rust-lang/cargo/pull/17333> for the reason for its removal.

## Offline Mode

The offline feature has been stabilized in the 1.36 release.
See the [`--offline` flag](../../../cargo-commands/shared-options/lockfile-network-and-manifest-options.md) for
more information on using the offline mode.

## pubtime

The `pubtime` index field  has been stabilized in Rust 1.94.0.

## package-workspace

Multi-package publishing has been stabilized in Rust 1.90.0.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#alternate-registries).
