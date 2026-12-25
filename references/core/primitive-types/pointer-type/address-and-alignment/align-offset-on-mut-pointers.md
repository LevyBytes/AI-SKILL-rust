# `*mut T`: `align_offset`

```rust
#[must_use]
pub fn align_offset(self, align: usize) -> usize
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.36.0.

Computes the offset that needs to be applied to the pointer in order to make it aligned to
`align`.

If it is not possible to align the pointer, the implementation returns
`usize::MAX`.

The offset is expressed in number of `T` elements, and not bytes. The value returned can be
used with the `wrapping_add` method.

[The result may lie beyond the allocation: only its alignment is certain](align-offset-on-const-pointers.md).

## Panics

The function panics if `align` is not a power-of-two.

## Examples

Accessing adjacent `u8` as `u16`

```rust
# unsafe {
let mut x = [5_u8, 6, 7, 8, 9];
let ptr = x.as_mut_ptr();
let offset = ptr.align_offset(align_of::<u16>());

if offset < x.len() - 1 {
    let u16_ptr = ptr.add(offset).cast::<u16>();
    *u16_ptr = 0;

    assert!(x == [0, 0, 7, 8, 9] || x == [5, 0, 0, 8, 9]);
} else {
    // while the pointer can be aligned via `offset`, it would point
    // outside the allocation
}
# }
```

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L1544).
