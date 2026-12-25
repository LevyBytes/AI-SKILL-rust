# Specifying dependencies from other registries

To specify a dependency from a registry other than [crates.io](https://crates.io/) set the `registry` key
to the name of the registry to use:

```toml
[dependencies]
some-crate = { version = "1.0", registry = "my-registry" }
```

where `my-registry` is the registry name configured in `.cargo/config.toml` file.
See the [registries documentation](../registries/using-an-alternate-registry.md) for more information.

> [!NOTE]
> [crates.io](https://crates.io/) does not allow packages to be published with
> dependencies on code published outside of [crates.io](https://crates.io/).

Source: [`specifying-dependencies`](https://doc.rust-lang.org/1.100.1/cargo/reference/specifying-dependencies.html#specifying-dependencies-from-other-registries).
