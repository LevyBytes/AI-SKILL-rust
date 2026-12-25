# `Vec`: `as_mut_ptr`

```rust
pub const fn as_mut_ptr(&mut self) -> *mut T
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.37.0; const since 1.87.0.

Returns a raw mutable pointer to the vector's buffer, or a dangling
raw pointer valid for zero sized reads if the vector [didn't allocate](../../vec-module.md#memory-layout).

[The vector must outlive the pointer and must not reallocate](as-ptr.md).

This method guarantees that for the purpose of the aliasing model, this method
does not materialize a reference to the underlying slice, and thus the returned pointer
will remain valid when mixed with other calls to [`as_ptr`](as-ptr.md), `as_mut_ptr`,
and [`as_non_null`](as-non-null.md).
Note that calling other methods that materialize references to the slice,
or references to specific elements you are planning on accessing through this pointer,
may still invalidate this pointer.
See the second example below for how this guarantee can be used.

The method also guarantees that, as long as `T` is not zero-sized and the capacity is
nonzero, the pointer may be passed into [`dealloc`](../../../../core/alloc/global-alloc-trait/dealloc.md) with a layout of
`Layout::array::<T>(capacity)` in order to deallocate the backing memory. If this is done,
be careful not to run the destructor of the `Vec`, as dropping it will result in
double-frees. Wrapping the `Vec` in a [`ManuallyDrop`](../../../../core/mem/manually-drop-struct/manually-drop-struct.md) is the typical way to achieve this.

## Examples

```rust
// Allocate vector big enough for 4 elements.
let size = 4;
let mut x: Vec<i32> = Vec::with_capacity(size);
let x_ptr = x.as_mut_ptr();

// Initialize elements via raw pointer writes, then set length.
unsafe {
    for i in 0..size {
        *x_ptr.add(i) = i as i32;
    }
    x.set_len(size);
}
assert_eq!(&*x, &[0, 1, 2, 3]);
```

Due to the aliasing guarantee, the following code is legal:

```rust
unsafe {
    let mut v = vec![0];
    let ptr1 = v.as_mut_ptr();
    ptr1.write(1);
    let ptr2 = v.as_mut_ptr();
    ptr2.write(2);
    // Notably, the write to `ptr2` did *not* invalidate `ptr1`:
    ptr1.write(3);
}
```

Deallocating a vector using [`Box`](../../../boxed/box-struct/box-struct.md) (which uses [`dealloc`](../../../../core/alloc/global-alloc-trait/dealloc.md) internally):

```rust
use std::mem::{ManuallyDrop, MaybeUninit};

let mut v = ManuallyDrop::new(vec![0, 1, 2]);
let ptr = v.as_mut_ptr();
let capacity = v.capacity();
let slice_ptr: *mut [MaybeUninit<i32>] =
    std::ptr::slice_from_raw_parts_mut(ptr.cast(), capacity);
drop(unsafe { Box::from_raw(slice_ptr) });
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L1972).
