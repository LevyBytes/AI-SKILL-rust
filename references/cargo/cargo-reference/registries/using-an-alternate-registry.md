# Registries: using an alternate registry

## Registries

Cargo installs crates and fetches dependencies from a "registry". The default
registry is [crates.io](https://crates.io/). A registry contains an "index" which contains a
searchable list of available crates. A registry may also provide a web API to
support publishing new crates directly from Cargo.

> [!NOTE]
> If you are interested in mirroring or vendoring an existing registry,
> take a look at [Source Replacement](../specifying-dependencies/source-replacement/when-to-replace-a-source.md).

If you are implementing a registry server, see [Running a Registry](running-a-registry/what-a-registry-needs.md) for more
details about the protocol between Cargo and a registry.

If you're using a registry that requires authentication, see [Registry Authentication](authentication/choosing-credential-providers.md).
If you are implementing a credential provider, see [Credential Provider Protocol](authentication/provider-protocol.md)
for details.

## Using an Alternate Registry

To use a registry other than [crates.io](https://crates.io/), the name and index URL of the
registry must be added to a [`.cargo/config.toml` file](../configuration/config-files-and-precedence.md). The `registries`
table has a key for each registry, for example:

```toml
[registries]
my-registry = { index = "https://my-intranet:8080/git/index" }
```

The `index` key should be a URL to a git repository with the registry's index or a
Cargo sparse registry URL with the `sparse+` prefix.

A crate can then depend on a crate from another registry by specifying the
`registry` key and a value of the registry's name in that dependency's entry
in `Cargo.toml`:

```toml
# Sample Cargo.toml
[package]
name = "my-project"
version = "0.1.0"
edition = "2024"

[dependencies]
other-crate = { version = "1.0", registry = "my-registry" }
```

As with most config values, the index may be specified with an environment
variable instead of a config file. For example, setting the following
environment variable will accomplish the same thing as defining a config file:

```ignore
CARGO_REGISTRIES_MY_REGISTRY_INDEX=https://my-intranet:8080/git/index
```

> [!NOTE]
> [crates.io](https://crates.io/) does not accept packages that depend on crates from other
> registries.

Source: [`registries`](https://doc.rust-lang.org/1.100.1/cargo/reference/registries.html).
