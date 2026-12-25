# The `publish` field: limiting or preventing upload to a registry

The `publish` field can be used to control which registries names the package
may be published to:

```toml
[package]
# ...
publish = ["some-registry-name"]
```

To prevent a package from being published to a registry (like crates.io) by mistake,
for instance to keep a package private in a company,
you can omit the [`version`](name-version-and-authors.md#the-version-field) field.
If you'd like to be more explicit, you can disable publishing:

```toml
[package]
# ...
publish = false
```

If publish array contains a single registry, `cargo publish` command will use
it when `--registry` flag is not specified.

Source: [`manifest`](https://doc.rust-lang.org/1.100.1/cargo/reference/manifest.html#the-publish-field).
