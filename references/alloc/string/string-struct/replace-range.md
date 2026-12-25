# `String`: `replace_range`

```rust
pub fn replace_range<R>(&mut self, range: R, replace_with: &str)
where
    R: RangeBounds<usize>,
```

`impl String`. Stable since 1.27.0.

Removes the specified range in the string,
and replaces it with the given string.
The given string doesn't need to be the same length as the range.

## Panics

Panics if the range has `start_bound > end_bound`, or, if the range is
bounded on either end and does not lie on a [`char`](../../../core/primitive-types/char-type/char-type.md) boundary.

## Examples

```rust
let mut s = String::from("α is alpha, β is beta");
let beta_offset = s.find('β').unwrap_or(s.len());

// Replace the range up until the β from the string
s.replace_range(..beta_offset, "Α is capital alpha; ");
assert_eq!(s, "Α is capital alpha; β is beta");
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2122).
