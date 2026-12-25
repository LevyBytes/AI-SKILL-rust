# `str`: slicing with `[..end]`, `[begin..]` and pairs of `Bound`

## `SliceIndex<str>` for `(Bound<usize>, Bound<usize>)`

```rust
impl SliceIndex<str> for (Bound<usize>, Bound<usize>)
```

Stable since 1.73.0.

Implements substring slicing for arbitrary bounds.

Returns a slice of the given string bounded by the byte indices
provided by each bound.

This operation is *O*(1).

### Panics

Panics if `begin` or `end` (if it exists and once adjusted for
inclusion/exclusion) does not point to the starting byte offset of
a character (as defined by `is_char_boundary`), if `begin > end`, or if
`end > len`.

## `SliceIndex<str>` for `RangeTo<usize>`

```rust
impl SliceIndex<str> for RangeTo<usize>
```

Stable since 1.20.0; const is nightly-only: `const_index`.

Implements substring slicing with syntax `&self[.. end]` or `&mut self[.. end]`.

Returns a slice of the given string from the byte range \[0, `end`).
Equivalent to `&self[0 .. end]` or `&mut self[0 .. end]`.

This operation is *O*(1).

Prior to 1.20.0, these indexing operations were still supported by
direct implementation of `Index` and `IndexMut`.

### Panics

Panics if `end` does not point to the starting byte offset of a
character (as defined by `is_char_boundary`), or if `end > len`.

## `SliceIndex<str>` for `RangeFrom<usize>`

```rust
impl SliceIndex<str> for RangeFrom<usize>
```

Stable since 1.20.0; const is nightly-only: `const_index`.

Implements substring slicing with syntax `&self[begin ..]` or `&mut self[begin ..]`.

Returns a slice of the given string from the byte range \[`begin`, `len`).
Equivalent to `&self[begin .. len]` or `&mut self[begin .. len]`.

This operation is *O*(1).

Prior to 1.20.0, these indexing operations were still supported by
direct implementation of `Index` and `IndexMut`.

### Panics

Panics if `begin` does not point to the starting byte offset of
a character (as defined by `is_char_boundary`), or if `begin > len`.

Source: [`traits.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/traits.rs#L367).
