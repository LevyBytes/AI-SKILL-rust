# `Box`: `from_non_null_in`

```rust
pub unsafe fn from_non_null_in(raw: NonNull<T>, alloc: A) -> Self
```

`impl<T: ?Sized, A: Allocator> Box<T, A>`. Stable since 1.100.0.

Constructs a box from a `NonNull` pointer in the given allocator.

After calling this function, the `NonNull` pointer is owned by
the resulting `Box`. Specifically, the `Box` destructor will call
the destructor of `T` and free the allocated memory, except
in the cases described in the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) section.

## Safety

[Memory problems from improper use, such as a double free of one raw pointer](from-raw.md#safety).

[Exact safety requirements, and allocations of size zero](from-raw.md#safety).

In particular, if the size of the pointee, as reported by [`size_of_val`](../../../../core/mem/size-of-val-function.md), is
nonzero, then the raw pointer must point to a block of memory allocated by
`alloc`.
If the size of the pointee is zero, then the raw pointer can be any
sufficiently aligned pointer, e.g. [`NonNull::dangling`](../../../../core/ptr/non-null-struct/dangling.md).

Note that the [considerations for unsafe code](../../aliasing-rules-for-unsafe-code.md#considerations-for-unsafe-code) apply to all `Box<T, A>` values.

## Examples

Recreate a `Box` which was previously converted to a `NonNull` pointer
using [`Box::into_non_null_with_allocator`](into-non-null-with-allocator.md):

```rust
use std::alloc::System;

let x = Box::new_in(5, System);
let (non_null, alloc) = Box::into_non_null_with_allocator(x);
let x = unsafe { Box::from_non_null_in(non_null, alloc) };
```

Manually create a `Box` from scratch by using the system allocator:

```rust
use std::alloc::{Allocator, Layout, System};

unsafe {
    let non_null = System.allocate(Layout::new::<i32>())?.cast::<i32>();
    // In general .write is required to avoid attempting to destruct
    // the (uninitialized) previous contents of `non_null`.
    non_null.write(5);
    let x = Box::from_non_null_in(non_null, System);
}
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L1689).
