# `[credential-alias]`: short names for credential providers

* Type: string or array of strings
* Default: empty
* Environment: `CARGO_CREDENTIAL_ALIAS_<name>`

The `[credential-alias]` table defines credential provider aliases.
These aliases can be referenced as an element of the `registry.global-credential-providers`
array, or as a credential provider for a specific registry
under `registries.<NAME>.credential-provider`.

If specified as a string, the value will be split on spaces into path and arguments.

For example, to define an alias called `my-alias`:

```toml
[credential-alias]
my-alias = ["/usr/bin/cargo-credential-example", "--argument", "value", "--flag"]
```

See [Registry Authentication](../../registries/authentication/choosing-credential-providers.md) for more information.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#credential-alias).
