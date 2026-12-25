# `#[doc(hidden)]`: hiding an item from the documentation

Any item annotated with `#[doc(hidden)]` will not appear in the documentation,
unless the [`--document-hidden-items`](../../unstable-features/command-line-flags/document-hidden-items.md) flag is used.

You can find more information in the [`re-exports` chapter](../re-exports/how-re-exports-appear.md).

Source: [`the-doc-attribute`](https://doc.rust-lang.org/1.100.1/rustdoc/write-documentation/the-doc-attribute.html#hidden).
