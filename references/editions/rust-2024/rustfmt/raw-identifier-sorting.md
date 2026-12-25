# Rustfmt: raw identifier sorting

## Summary

`rustfmt` now properly sorts [raw identifiers](../../../language/lexical-structure/identifiers.md#raw-identifiers).

## Details

The [Rust Style Guide](../../../style/introduction/about-the-style-guide.md) includes [rules for sorting](../../../style/introduction/sorting.md) that `rustfmt` applies in various contexts, such as on imports.

Prior to the 2024 Edition, when sorting rustfmt would use the leading `r#` token instead of the ident which led to unwanted results. For example:

```rust,ignore
use websocket::client::ClientBuilder;
use websocket::r#async::futures::Stream;
use websocket::result::WebSocketError;
```

In the 2024 Edition, `rustfmt` now produces:

```rust,ignore
use websocket::r#async::futures::Stream;
use websocket::client::ClientBuilder;
use websocket::result::WebSocketError;
```

## Migration

[Applying the change with `cargo fmt`, and style editions](version-sorting.md#migration).

Source: [`rustfmt-raw-identifier-sorting`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/rustfmt-raw-identifier-sorting.html).
