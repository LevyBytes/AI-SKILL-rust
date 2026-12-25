# `Box`: `from_raw`

```rust
#[must_use = "call `drop(Box::from_raw(ptr))` if you intend to drop the `Box`"]
pub unsafe fn from_raw(raw: *mut T) -> Self
```

`impl<T: ?Sized> Box<T>`. Stable since 1.4.0.

Constructs a box from a raw pointer.

After calling this function, the raw pointer is owned by the
resulting `Box`. Specifically, the `Box` destructor will call
the destructor of `T` and free the allocated memory. For this
to be safe, the memory must have been allocated in accordance
with the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) used by `Box` .

## Safety

This function is unsafe because improper use may lead to
memory problems. For example, a double-free may occur if the
function is called twice on the same raw pointer.

The exact safety requirements are described in the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) section, together
with recommendations about how to handle the special case of zero-sized allocations
correctly.

In particular, if the size of the pointee, as reported by [`size_of_val`](../../../../core/mem/size-of-val-function.md), is
nonzero, then the raw pointer must point to a block of memory allocated by
[`Global`](../../../allocation/global-allocator-wrapper.md).
If the size of the pointee is zero, then the raw pointer can be any
sufficiently aligned non-null pointer, e.g. [`ptr::dangling`](../../../../core/ptr/dangling-and-dangling-mut.md).

Note that the [considerations for unsafe code](../../aliasing-rules-for-unsafe-code.md#considerations-for-unsafe-code) apply to all `Box<T>` values.

## Examples

Recreate a `Box` which was previously converted to a raw pointer
using [`Box::into_raw`](into-raw.md):

```rust
let x = Box::new(5);
let ptr = Box::into_raw(x);
let x = unsafe { Box::from_raw(ptr) };
```

Manually create a `Box` from scratch by using the global allocator:

```rust
use std::alloc::{alloc, Layout};

unsafe {
    let ptr = alloc(Layout::new::<i32>()) as *mut i32;
    // In general .write is required to avoid attempting to destruct
    // the (uninitialized) previous contents of `ptr`, though for this
    // simple example `*ptr = 5` would have worked as well.
    ptr.write(5);
    let x = Box::from_raw(ptr);
}
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L1374).
