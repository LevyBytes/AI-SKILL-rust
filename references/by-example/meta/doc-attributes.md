# Doc attributes: `inline`, `no_inline` and `hidden`

Below are a few examples of the most common `#[doc]` attributes used with
`rustdoc`.

## `inline`

Used to inline docs, instead of linking out to separate page.

```rust,ignore
#[doc(inline)]
pub use bar::Bar;

/// bar docs
pub mod bar {
    /// the docs for Bar
    pub struct Bar;
}
```

## `no_inline`

Used to prevent linking out to separate page or anywhere.

```rust,ignore
// Example from libcore/prelude
#[doc(no_inline)]
pub use crate::mem::drop;
```

## `hidden`

Using this tells `rustdoc` not to include this in documentation:

```rust,editable,ignore
// Example from the futures-rs library
#[doc(hidden)]
pub use self::async_await::*;
```

For documentation, `rustdoc` is widely used by the community. It's what is used
to generate the [std library docs](../../std/std-crate-and-what-its-documentation-contains.md).

## See also:

- [The Rust Book: Making Useful Documentation Comments](../../book/more-about-cargo-and-crates-io/making-useful-documentation-comments.md#making-useful-documentation-comments)
- [The rustdoc Book](../../rustdoc/what-is-rustdoc/first-run-on-a-crate.md)
- [The Reference: Doc comments](../../language/lexical-structure/comments.md#doc-comments)
- [RFC 1574: API Documentation Conventions](https://rust-lang.github.io/rfcs/1574-more-api-documentation-conventions.html#appendix-a-full-conventions-text)
- [RFC 1946: Relative links to other items from doc comments (intra-rustdoc links)](https://rust-lang.github.io/rfcs/1946-intra-rustdoc-links.html)
- [Is there any documentation style guide for comments? (reddit)](https://www.reddit.com/r/rust/comments/ahb50s/is_there_any_documentation_style_guide_for/)

Source: [`doc`](https://doc.rust-lang.org/1.100.1/rust-by-example/meta/doc.html#doc-attributes).
