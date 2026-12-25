# `std::str::Lines` struct and the deprecated `LinesAny`

## `LinesAny` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct LinesAny<'a>(/* private fields */);
```

`std::str::LinesAny`, also `core::str::LinesAny`. Stable since 1.0.0. Deprecated since 1.4.0: use lines()/Lines instead now.

Created with the method [`lines_any`](../primitive-types/str-type/iterating/lines-and-lines-any.md#lines_any).

### Trait implementations

```rust
impl<'a> Clone for LinesAny<'a>
impl<'a> Debug for LinesAny<'a>
impl<'a> Iterator for LinesAny<'a>
impl<'a> DoubleEndedIterator for LinesAny<'a>
impl FusedIterator for LinesAny<'_>
```

## `Lines` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Lines<'a>(/* private fields */);
```

`std::str::Lines`, also `core::str::Lines`. Stable since 1.0.0.

An iterator over the lines of a string, as string slices.

This struct is created with the [`lines`](../primitive-types/str-type/iterating/lines-and-lines-any.md#lines) method on [`str`](../primitive-types/str-type/str-type.md).
See its documentation for more.

### `remainder`

```rust
#[must_use]
pub fn remainder(&self) -> Option<&'a str>
```

`impl<'a> Lines<'a>`. Nightly-only: `str_lines_remainder`.

Returns the remaining lines of the split string.

#### Examples

```rust
#![feature(str_lines_remainder)]

let mut lines = "a\nb\nc\nd".lines();
assert_eq!(lines.remainder(), Some("a\nb\nc\nd"));

lines.next();
assert_eq!(lines.remainder(), Some("b\nc\nd"));

lines.by_ref().for_each(drop);
assert_eq!(lines.remainder(), None);
```

### Trait implementations

```rust
impl<'a> Clone for Lines<'a>
impl<'a> Debug for Lines<'a>
impl<'a> Iterator for Lines<'a>
impl<'a> DoubleEndedIterator for Lines<'a>
impl FusedIterator for Lines<'_>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L1228).
