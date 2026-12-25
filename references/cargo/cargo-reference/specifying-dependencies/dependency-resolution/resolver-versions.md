# Resolver versions: the `resolver` field

Different resolver behavior can be specified through the resolver
version in `Cargo.toml` like this:

```toml
[package]
name = "my-package"
version = "1.0.0"
resolver = "2"
```

- `"1"` (default)
- `"2"` ([`edition = "2021"`](../../the-manifest-format/edition-field.md#the-edition-field) default): Introduces changes in [feature
unification](features.md). See the [features chapter](../../features/resolver-version-two.md#feature-resolver-version-2) for more
details.
- `"3"` ([`edition = "2024"`](../../the-manifest-format/edition-field.md#the-edition-field) default, requires Rust 1.84+): Change the default for [`resolver.incompatible-rust-versions`](../../configuration/resolver.md#resolverincompatible-rust-versions) from `allow` to `fallback`

The resolver is a global option that affects the entire workspace. The
`resolver` version in dependencies is ignored, only the value in the top-level
package will be used. If using a [virtual workspace](../../workspaces/root-package-and-virtual-manifest.md#virtual-workspace), the version should be
specified in the `[workspace]` table, for example:

```toml
[workspace]
members = ["member1", "member2"]
resolver = "2"
```

> **MSRV:** Requires 1.51+

Source: [`resolver`](https://doc.rust-lang.org/1.100.1/cargo/reference/resolver.html#resolver-versions).
