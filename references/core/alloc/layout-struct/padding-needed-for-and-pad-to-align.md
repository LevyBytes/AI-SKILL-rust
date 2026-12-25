# `Layout`: padding with `padding_needed_for` and `pad_to_align`

## `padding_needed_for`

```rust
#[must_use = "this returns the padding needed, without modifying the `Layout`"]
pub const fn padding_needed_for(&self, alignment: Alignment) -> usize
```

`impl Layout`. Nightly-only: `ptr_alignment_type`.

Returns the amount of padding we must insert after `self`
to ensure that the following address will satisfy `alignment`.

e.g., if `self.size()` is 9, then `self.padding_needed_for(alignment4)`
(where `alignment4.as_usize() == 4`)
returns 3, because that is the minimum number of bytes of
padding required to get a 4-aligned address (assuming that the
corresponding memory block starts at a 4-aligned address).

Note that the utility of the returned value requires `alignment`
to be less than or equal to the alignment of the starting
address for the whole allocated block of memory. One way to
satisfy this constraint is to ensure `alignment.as_usize() <= self.align()`.

## `pad_to_align`

```rust
#[must_use = "this returns a new `Layout`, without modifying the original"]
pub const fn pad_to_align(&self) -> Layout
```

`impl Layout`. Stable since 1.44.0; const since 1.85.0.

Creates a layout by rounding the size of this layout up to a multiple
of the layout's alignment.

This is equivalent to adding the result of `padding_needed_for`
to the layout's current size.

Source: [`layout.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/layout.rs#L341).
