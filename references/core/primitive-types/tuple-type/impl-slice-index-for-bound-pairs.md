# `tuple`: `SliceIndex<str>` for `(Bound<usize>, Bound<usize>)`

```rust
impl SliceIndex<str> for (Bound<usize>, Bound<usize>)
```

Stable since 1.73.0.

Implements substring slicing for arbitrary bounds.

Returns a slice of the given string bounded by the byte indices
provided by each bound.

This operation is *O*(1).

## Panics

Panics if `begin` or `end` (if it exists and once adjusted for
inclusion/exclusion) does not point to the starting byte offset of
a character (as defined by `is_char_boundary`), if `begin > end`, or if
`end > len`.

Source: [`traits.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/traits.rs#L367).
