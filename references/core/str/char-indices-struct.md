# `std::str::CharIndices` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct CharIndices<'a> { /* private fields */ }
```

`std::str::CharIndices`, also `core::str::CharIndices`. Stable since 1.0.0.

An iterator over the [`char`](../primitive-types/char-type/char-type.md)s of a string slice, and their positions.

This struct is created by the [`char_indices`](../primitive-types/str-type/iterating/char-indices.md) method on [`str`](../primitive-types/str-type/str-type.md).
See its documentation for more.

## `as_str`

```rust
#[must_use]
pub fn as_str(&self) -> &'a str
```

`impl<'a> CharIndices<'a>`. Stable since 1.4.0.

Views the underlying data as a subslice of the original data.

This has the same lifetime as the original slice, and so the
iterator can continue to be used while this exists.

## `offset`

```rust
#[must_use]
pub fn offset(&self) -> usize
```

`impl<'a> CharIndices<'a>`. Stable since 1.82.0.

Returns the byte position of the next character, or the length
of the underlying string if there are no more characters.

This means that, when the iterator has not been fully consumed,
the returned value will match the index that will be returned
by the next call to `next()`.

### Examples

```rust
let mut chars = "a楽".char_indices();

// `next()` has not been called yet, so `offset()` returns the byte
// index of the first character of the string, which is always 0.
assert_eq!(chars.offset(), 0);
// As expected, the first call to `next()` also returns 0 as index.
assert_eq!(chars.next(), Some((0, 'a')));

// `next()` has been called once, so `offset()` returns the byte index
// of the second character ...
assert_eq!(chars.offset(), 1);
// ... which matches the index returned by the next call to `next()`.
assert_eq!(chars.next(), Some((1, '楽')));

// Once the iterator has been consumed, `offset()` returns the length
// in bytes of the string.
assert_eq!(chars.offset(), 4);
assert_eq!(chars.next(), None);
```

## Trait implementations

```rust
impl<'a> Clone for CharIndices<'a>
impl<'a> Debug for CharIndices<'a>
impl<'a> Iterator for CharIndices<'a>
impl<'a> DoubleEndedIterator for CharIndices<'a>
impl FusedIterator for CharIndices<'_>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L172).
