# `RangeFrom`: indexing slices and `str` with `[start..]`

## `SliceIndex<[T]>` for `RangeFrom<usize>`

```rust
impl<T> SliceIndex<[T]> for RangeFrom<usize>
```

Stable since 1.15.0; const is nightly-only: `const_index`.

The methods `index` and `index_mut` panic if the start of the range is out of bounds.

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

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/index.rs#L516), [`traits.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/traits.rs).
