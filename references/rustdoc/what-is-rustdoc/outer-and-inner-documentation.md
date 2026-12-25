# Outer `///` and inner `//!` documentation

The `///` syntax is used to document the item present after it.
That's why it is called an outer documentation.
There is another syntax: `//!`, which is used to document the
item it is present inside. It is called an inner documentation.
It is often used when documenting the entire crate,
because nothing comes before it: it is the root of the crate.
So in order to document an entire crate, you need to use `//!` syntax.
For example:

``` rust
//! This is my first rust crate
```

When used in the crate root, it documents the item it is inside,
which is the crate itself.

For more information about the `//!` syntax, see [the Book](../../book/more-about-cargo-and-crates-io/contained-item-comments.md).

Source: [`what-is-rustdoc`](https://doc.rust-lang.org/1.100.1/rustdoc/what-is-rustdoc.html#outer-and-inner-documentation).
