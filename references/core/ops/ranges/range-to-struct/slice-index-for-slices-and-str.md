# `RangeTo`: indexing slices and `str` with `[..end]`

## `SliceIndex<[T]>` for `RangeTo<usize>`

```rust
impl<T> SliceIndex<[T]> for RangeTo<usize>
```

Stable since 1.15.0; const is nightly-only: `const_index`.

The methods `index` and `index_mut` panic if the end of the range is out of bounds.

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

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/index.rs#L475), [`traits.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/traits.rs).
