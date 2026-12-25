# `NonNull`: `get_unchecked_mut`

```rust
pub const unsafe fn get_unchecked_mut<I>(self, index: I) -> NonNull<I::Output>
where
    I: SliceIndex<[T]>,
```

`impl<T> NonNull<[T]>`. Nightly-only: `slice_ptr_get`; const is nightly-only: `const_index`.

Returns a raw pointer to an element or subslice, without doing bounds
checking.

Calling this method with an [out-of-bounds index](add-and-byte-add.md#add) or when `self` is not dereferenceable
is *[undefined behavior](../../../language/unsafety/behavior-considered-undefined.md)* even if the resulting pointer is not used.

## Examples

```rust
#![feature(slice_ptr_get)]
use std::ptr::NonNull;

let x = &mut [1, 2, 4];
let x = NonNull::slice_from_raw_parts(NonNull::new(x.as_mut_ptr()).unwrap(), x.len());

unsafe {
    assert_eq!(x.get_unchecked_mut(1).as_ptr(), x.as_non_null_ptr().as_ptr().add(1));
}
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L1610).
