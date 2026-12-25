# The `documentation`, `homepage` and `repository` fields

## The `documentation` field

The `documentation` field specifies a URL to a website hosting the crate's
documentation. If no URL is specified in the manifest file, [crates.io](https://crates.io/) will
automatically link your crate to the corresponding [docs.rs](https://docs.rs/) page when the
documentation has been built and is available (see [docs.rs queue](https://docs.rs/releases/queue)).

```toml
[package]
# ...
documentation = "https://docs.rs/bitflags"
```

## The `homepage` field

The `homepage` field should be a URL to a site that is the home page for your
package.

```toml
[package]
# ...
homepage = "https://serde.rs"
```

A value should only be set for `homepage` if there is a dedicated website for
the crate other than the source repository or API documentation. Do not make
`homepage` redundant with either the `documentation` or `repository` values.

## The `repository` field

The `repository` field should be a URL to the source repository for your
package.

```toml
[package]
# ...
repository = "https://github.com/rust-lang/cargo"
```

Source: [`manifest`](https://doc.rust-lang.org/1.100.1/cargo/reference/manifest.html#the-documentation-field).
