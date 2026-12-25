# `Box`: `from_non_null`

```rust
#[must_use = "call `drop(Box::from_non_null(ptr))` if you intend to drop the `Box`"]
pub unsafe fn from_non_null(ptr: NonNull<T>) -> Self
```

`impl<T: ?Sized> Box<T>`. Stable since 1.99.0.

Constructs a box from a `NonNull` pointer.

After calling this function, the `NonNull` pointer is owned by
the resulting `Box`. Specifically, the `Box` destructor will call
the destructor of `T` and free the allocated memory. For this
to be safe, the memory must have been allocated in accordance
with the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) used by `Box` .

## Safety

This function is unsafe because improper use may lead to
memory problems. For example, a double-free may occur if the
function is called twice on the same `NonNull` pointer.

[Exact safety requirements, and allocations of size zero](from-raw.md#safety).

In particular, if the size of the pointee, as reported by [`size_of_val`](../../../../core/mem/size-of-val-function.md), is
nonzero, then the raw pointer must point to a block of memory allocated by
[`Global`](../../../allocation/global-allocator-wrapper.md).
If the size of the pointee is zero, then the raw pointer can be any
sufficiently aligned pointer, e.g. [`NonNull::dangling`](../../../../core/ptr/non-null-struct/dangling.md).

Note that the [considerations for unsafe code](../../aliasing-rules-for-unsafe-code.md#considerations-for-unsafe-code) apply to all `Box<T>` values.

## Examples

Recreate a `Box` which was previously converted to a `NonNull`
pointer using [`Box::into_non_null`](into-non-null.md):

```rust
let x = Box::new(5);
let non_null = Box::into_non_null(x);
let x = unsafe { Box::from_non_null(non_null) };
```

Manually create a `Box` from scratch by using the global allocator:

```rust
use std::alloc::{alloc, Layout};
use std::ptr::NonNull;

unsafe {
    let non_null = NonNull::new(alloc(Layout::new::<i32>()).cast::<i32>())
        .expect("alloc should have successfully allocated memory");
    // In general .write is required to avoid attempting to destruct
    // the (uninitialized) previous contents of `non_null`.
    non_null.write(5);
    let x = Box::from_non_null(non_null);
}
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L1434).
