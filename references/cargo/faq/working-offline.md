# How can Cargo work offline?

The [`--offline`](../cargo-commands/shared-options/lockfile-network-and-manifest-options.md) or
 [`--frozen`](../cargo-commands/shared-options/lockfile-network-and-manifest-options.md) flags tell Cargo to not
 touch the network. It returns an error in case it would access the network.
You can use [`cargo fetch`](../cargo-commands/build-commands/cargo-fetch-command.md) in one project to download
dependencies before going offline, and then use those same dependencies in
another project. Refer to [configuration value](../cargo-reference/configuration/network-and-registries/net.md#netoffline)) to set via
Cargo configuration.

Vendoring is also related, for more information see documentation on [source
replacement](../cargo-reference/specifying-dependencies/source-replacement/when-to-replace-a-source.md).

Source: [`faq`](https://doc.rust-lang.org/1.100.1/cargo/faq.html#how-can-cargo-work-offline).
