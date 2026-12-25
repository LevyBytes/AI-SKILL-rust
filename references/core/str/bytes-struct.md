# `std::str::Bytes` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Bytes<'a>(/* private fields */);
```

`std::str::Bytes`, also `core::str::Bytes`. Stable since 1.0.0.

An iterator over the bytes of a string slice.

This struct is created by the [`bytes`](../primitive-types/str-type/iterating/bytes.md) method on [`str`](../primitive-types/str-type/str-type.md).
See its documentation for more.

## Trait implementations

```rust
impl<'a> Clone for Bytes<'a>
impl<'a> Debug for Bytes<'a>
impl Iterator for Bytes<'_>
impl DoubleEndedIterator for Bytes<'_>
impl ExactSizeIterator for Bytes<'_>
impl FusedIterator for Bytes<'_>
impl TrustedLen for Bytes<'_>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L284).
