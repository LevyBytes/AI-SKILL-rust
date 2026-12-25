# `std::str::Chars` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Chars<'a> { /* private fields */ }
```

`std::str::Chars`, also `core::str::Chars`. Stable since 1.0.0.

An iterator over the [`char`](../primitive-types/char-type/char-type.md)s of a string slice.

This struct is created by the [`chars`](../primitive-types/str-type/iterating/chars.md) method on [`str`](../primitive-types/str-type/str-type.md).
See its documentation for more.

## `as_str`

```rust
#[must_use]
pub fn as_str(&self) -> &'a str
```

`impl<'a> Chars<'a>`. Stable since 1.4.0.

Views the underlying data as a subslice of the original data.

This has the same lifetime as the original slice, and so the
iterator can continue to be used while this exists.

### Examples

```rust
let mut chars = "abc".chars();

assert_eq!(chars.as_str(), "abc");
chars.next();
assert_eq!(chars.as_str(), "bc");
chars.next();
chars.next();
assert_eq!(chars.as_str(), "");
```

## Trait implementations

```rust
impl<'a> Clone for Chars<'a>
impl<'a> Iterator for Chars<'a>
impl Debug for Chars<'_>
impl<'a> DoubleEndedIterator for Chars<'a>
impl FusedIterator for Chars<'_>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L30).
