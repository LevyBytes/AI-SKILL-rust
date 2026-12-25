# `RangeInclusive`: indexing slices and `str` with `[start..=end]`

## `SliceIndex<[T]>` for `RangeInclusive<usize>`

```rust
impl<T> SliceIndex<[T]> for RangeInclusive<usize>
```

Stable since 1.26.0; const is nightly-only: `const_index`.

The methods `index` and `index_mut` panic if:

- the start of the range is greater than the end of the range or
- the end of the range is out of bounds.

## `SliceIndex<str>` for `RangeInclusive<usize>`

```rust
impl SliceIndex<str> for RangeInclusive<usize>
```

Stable since 1.26.0; const is nightly-only: `const_index`.

Implements substring slicing with syntax `&self[begin ..= end]` or `&mut self[begin ..= end]`.

Returns a slice of the given string from the byte range
[`begin`, `end`]. Equivalent to `&self [begin .. end + 1]` or `&mut self[begin .. end + 1]`, except if `end` has the maximum value for
`usize`.

This operation is *O*(1).

### Panics

Panics if `begin` does not point to the starting byte offset of
a character (as defined by `is_char_boundary`), if `end` does not point
to the ending byte offset of a character (`end + 1` is either a starting
byte offset or equal to `len`), if `begin > end`, or if `end >= len`.

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/index.rs#L651), [`traits.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/traits.rs).
