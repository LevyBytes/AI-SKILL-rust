# `RangeToInclusive`: indexing slices and `str` with `[..=end]`

## `SliceIndex<[T]>` for `RangeToInclusive<usize>`

```rust
impl<T> SliceIndex<[T]> for RangeToInclusive<usize>
```

Stable since 1.26.0; const is nightly-only: `const_index`.

The methods `index` and `index_mut` panic if the end of the range is out of bounds.

## `SliceIndex<str>` for `RangeToInclusive<usize>`

```rust
impl SliceIndex<str> for RangeToInclusive<usize>
```

Stable since 1.26.0; const is nightly-only: `const_index`.

Implements substring slicing with syntax `&self[..= end]` or `&mut self[..= end]`.

Returns a slice of the given string from the byte range \[0, `end`\].
Equivalent to `&self [0 .. end + 1]`, except if `end` has the maximum
value for `usize`.

This operation is *O*(1).

### Panics

Panics if `end` does not point to the ending byte offset of a character
(`end + 1` is either a starting byte offset as defined by
`is_char_boundary`, or equal to `len`), or if `end >= len`.

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/index.rs#L752), [`traits.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/traits.rs).
