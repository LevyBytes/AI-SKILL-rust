# `Box`: `from_raw_in`

```rust
pub unsafe fn from_raw_in(raw: *mut T, alloc: A) -> Self
```

`impl<T: ?Sized, A: Allocator> Box<T, A>`. Stable since 1.100.0.

Constructs a box from a raw pointer in the given allocator.

After calling this function, the raw pointer is owned by the
resulting `Box`. Specifically, the `Box` destructor will call
the destructor of `T` and free the allocated memory, except
in the cases described in the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) section.

## Safety

[Memory problems from improper use, such as a double free of one raw pointer](from-raw.md#safety).

[Exact safety requirements, and allocations of size zero](from-raw.md#safety).

In particular, if the size of the pointee, as reported by [`size_of_val`](../../../../core/mem/size-of-val-function.md), is
nonzero, then the raw pointer must point to a block of memory allocated by
`alloc`.
If the size of the pointee is zero, then the raw pointer can be any
sufficiently aligned non-null pointer, e.g. [`ptr::dangling`](../../../../core/ptr/dangling-and-dangling-mut.md).

Note that the [considerations for unsafe code](../../aliasing-rules-for-unsafe-code.md#considerations-for-unsafe-code) apply to all `Box<T, A>` values.

## Examples

Recreate a `Box` which was previously converted to a raw pointer
using [`Box::into_raw_with_allocator`](into-raw-with-allocator.md):

```rust
use std::alloc::System;

let x = Box::new_in(5, System);
let (ptr, alloc) = Box::into_raw_with_allocator(x);
let x = unsafe { Box::from_raw_in(ptr, alloc) };
```

Manually create a `Box` from scratch by using the system allocator:

```rust
#![feature(slice_ptr_get)]

use std::alloc::{Allocator, Layout, System};

unsafe {
    let ptr = System.allocate(Layout::new::<i32>())?.as_mut_ptr() as *mut i32;
    // In general .write is required to avoid attempting to destruct
    // the (uninitialized) previous contents of `ptr`, though for this
    // simple example `*ptr = 5` would have worked as well.
    ptr.write(5);
    let x = Box::from_raw_in(ptr, System);
}
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L1630).
