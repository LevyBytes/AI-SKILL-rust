# `std::str::EncodeUtf16` struct

```rust
pub struct EncodeUtf16<'a> { /* private fields */ }
```

`std::str::EncodeUtf16`, also `core::str::EncodeUtf16`. Stable since 1.8.0.

An iterator of [`u16`](../primitive-types/integer-types/unsigned-types.md) over the string encoded as UTF-16.

This struct is created by the [`encode_utf16`](../primitive-types/str-type/utf8-and-bytes/encode-utf16.md) method on [`str`](../primitive-types/str-type/str-type.md).
See its documentation for more.

## Trait implementations

```rust
impl<'a> Clone for EncodeUtf16<'a>
impl Debug for EncodeUtf16<'_>
impl<'a> Iterator for EncodeUtf16<'a>
impl FusedIterator for EncodeUtf16<'_>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L1486).
