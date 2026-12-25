# `std::str::SplitWhitespace` struct

```rust
pub struct SplitWhitespace<'a> { /* private fields */ }
```

`std::str::SplitWhitespace`, also `core::str::SplitWhitespace`. Stable since 1.1.0.

An iterator over the non-whitespace substrings of a string,
separated by any amount of whitespace.

This struct is created by the [`split_whitespace`](../primitive-types/str-type/splitting/split-whitespace.md) method on [`str`](../primitive-types/str-type/str-type.md).
See its documentation for more.

## `remainder`

```rust
#[must_use]
pub fn remainder(&self) -> Option<&'a str>
```

`impl<'a> SplitWhitespace<'a>`. Nightly-only: `str_split_whitespace_remainder`.

Returns remainder of the split string

### Examples

```rust
#![feature(str_split_whitespace_remainder)]

let mut split = "Mary had a little lamb".split_whitespace();
assert_eq!(split.remainder(), Some("Mary had a little lamb"));

split.next();
assert_eq!(split.remainder(), Some("had a little lamb"));

split.by_ref().for_each(drop);
assert_eq!(split.remainder(), None);
```

## Trait implementations

```rust
impl<'a> Clone for SplitWhitespace<'a>
impl<'a> Debug for SplitWhitespace<'a>
impl<'a> Iterator for SplitWhitespace<'a>
impl<'a> DoubleEndedIterator for SplitWhitespace<'a>
impl FusedIterator for SplitWhitespace<'_>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L1268).
