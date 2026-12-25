# `core::slice::SplitAsciiWhitespace` struct

```rust
pub struct SplitAsciiWhitespace<'a> { /* private fields */ }
```

`core::slice::SplitAsciiWhitespace`. Nightly-only: `u8_split_ascii_whitespace`.

An iterator over the non-ASCII-whitespace subslices of a byte slice,
separated by any amount of ASCII whitespace.

This struct is created by the [`split_ascii_whitespace`](../primitive-types/slice-type/ascii-and-utf8/split-ascii-whitespace.md) method on [`[u8]`](../primitive-types/slice-type/slice-type.md).
See its documentation for more.

## `remainder`

```rust
#[must_use]
pub fn remainder(&self) -> Option<&'a [u8]>
```

`impl<'a> SplitAsciiWhitespace<'a>`. Nightly-only: `u8_split_ascii_whitespace`.

Returns remainder of the split slice.

If the iterator is empty, returns `None`.

### Examples

```rust
#![feature(u8_split_ascii_whitespace)]

let mut split = b"Mary had a little lamb".split_ascii_whitespace();
assert_eq!(split.remainder(), Some(b"Mary had a little lamb".as_slice()));

split.next();
assert_eq!(split.remainder(), Some(b"had a little lamb".as_slice()));

split.by_ref().for_each(drop);
assert_eq!(split.remainder(), None);
```

## Trait implementations

```rust
impl<'a> Clone for SplitAsciiWhitespace<'a>
impl<'a> Debug for SplitAsciiWhitespace<'a>
impl<'a> Iterator for SplitAsciiWhitespace<'a>
impl<'a> DoubleEndedIterator for SplitAsciiWhitespace<'a>
impl FusedIterator for SplitAsciiWhitespace<'_>
```

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/ascii.rs#L392).
