# `Alignment`: `mask`

```rust
pub const fn mask(self) -> usize
```

`impl Alignment`. Nightly-only: `ptr_alignment_type`.

Returns a bit mask that can be used to match this alignment.

This is equivalent to `!(self.as_usize() - 1)`.

## Examples

```rust
#![feature(ptr_mask)]
#![feature(ptr_alignment_type)]
use std::mem::Alignment;
use std::ptr::NonNull;

#[repr(align(1))] struct Align1(u8);
#[repr(align(2))] struct Align2(u16);
#[repr(align(4))] struct Align4(u32);
let one = <NonNull<Align1>>::dangling().as_ptr();
let two = <NonNull<Align2>>::dangling().as_ptr();
let four = <NonNull<Align4>>::dangling().as_ptr();

assert_eq!(four.mask(Alignment::of::<Align1>().mask()), four);
assert_eq!(four.mask(Alignment::of::<Align2>().mask()), four);
assert_eq!(four.mask(Alignment::of::<Align4>().mask()), four);
assert_ne!(one.mask(Alignment::of::<Align4>().mask()), one);
```

Source: [`alignment.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/alignment.rs#L282).
