# `feature-metadata`: table syntax and `doc` text for features

* Tracking Issue: [#14157](https://github.com/rust-lang/cargo/issues/14157)
* RFC: [#3416](https://github.com/rust-lang/rfcs/blob/master/text/3416-feature-metadata.md)

This allows defining features with a metadata table.

```toml
cargo-features = ["feature-metadata"]

[package]
# ...

[features]
# same as `foo = []`
foo = { enables = [] }
```

The required `enables` field is equivalent to the array-of-strings syntax.

For other metadata fields, see the subsections below.

## feature-documentation

* Tracking Issue: [#17445](https://github.com/rust-lang/cargo/issues/17445)
* RFC: [#3485](https://github.com/rust-lang/rfcs/blob/master/text/3485-feature-documentation.md)

This adds a `doc` field to the feature table,
which provides documentation for the feature.

```toml
cargo-features = ["feature-metadata"]

[package]
# ...

[features.serde]
enables = []
doc = "Enables support for serialization and deserialization via serde."
```

The documentation can be consumed and displayed by tools.
It can be a multi-line TOML string, contain multiple paragraphs, and use Markdown markup,
similarly to Rust doc comments.
Tools may only display the first paragraph in some contexts, which should therefore be
relatively short and make sense without the rest of the description.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#feature-metadata).
