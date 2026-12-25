# `Layout`: raising the alignment with `align_to` and `adjust_alignment_to`

## `align_to`

```rust
pub const fn align_to(&self, align: usize) -> Result<Self, LayoutError>
```

`impl Layout`. Stable since 1.44.0; const since 1.85.0.

Creates a layout describing the record that can hold a value
of the same layout as `self`, but that also is aligned to
alignment `align` (measured in bytes).

If `self` already meets the prescribed alignment, then returns
`self`.

Note that this method does not add any padding to the overall
size, regardless of whether the returned layout has a different
alignment. In other words, if `K` has size 16, `K.align_to(32)`
will *still* have size 16.

Returns an error if the combination of `self.size()` and the given
`align` violates the conditions listed in [`Layout::from_size_align`](from-size-align-and-from-size-alignment.md#from_size_align).

## `adjust_alignment_to`

```rust
pub const fn adjust_alignment_to(&self, alignment: Alignment) -> Result<Self, LayoutError>
```

`impl Layout`. Nightly-only: `ptr_alignment_type`.

Creates a layout describing the record that can hold a value
of the same layout as `self`, but that also is aligned to
alignment `alignment`.

If `self` already meets the prescribed alignment, then returns
`self`.

Note that this method does not add any padding to the overall
size, regardless of whether the returned layout has a different
alignment. In other words, if `K` has size 16, `K.align_to(32)`
will *still* have size 16.

Returns an error if the combination of `self.size()` and the given
`alignment` violates the conditions listed in [`Layout::from_size_alignment`](from-size-align-and-from-size-alignment.md#from_size_alignment).

Source: [`layout.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/layout.rs#L297).
