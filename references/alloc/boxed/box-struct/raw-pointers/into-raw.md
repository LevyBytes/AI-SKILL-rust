# `Box`: `into_raw`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_raw(b: Self) -> *mut T
```

`impl<T: ?Sized> Box<T>`. Stable since 1.4.0.

Consumes the `Box`, returning a wrapped raw pointer.

The pointer will be properly aligned and non-null.

After calling this function, the caller is responsible for the
memory previously managed by the `Box`. In particular, the
caller should properly destroy `T` and release the memory, taking
into account the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) used by `Box`. The easiest way to
do this is to convert the raw pointer back into a `Box` with the
[`Box::from_raw`](from-raw.md) function, allowing the `Box` destructor to perform
the cleanup.

While manually deallocating the pointer through [`deallocate`](../../../../core/alloc/allocator-trait/deallocate.md)
is possible, you must only do this if the pointee's size, as reported by
[`size_of_val`](../../../../core/mem/size-of-val-function.md), is non-zero (the `Box` may be a dangling pointer
otherwise). See the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) section for more details.

Note: this is an associated function, which means that you have
to call it as `Box::into_raw(b)` instead of `b.into_raw()`. This
is so that there is no conflict with a method on the inner type.

## Examples

Converting the raw pointer back into a `Box` with [`Box::from_raw`](from-raw.md)
for automatic cleanup:

```rust
let x = Box::new(String::from("Hello"));
let ptr = Box::into_raw(x);
let x = unsafe { Box::from_raw(ptr) };
```

Manual cleanup by explicitly running the destructor and deallocating
the memory:

```rust
use std::alloc::{dealloc, Layout};
use std::ptr;

let x = Box::new(String::from("Hello"));
let ptr = Box::into_raw(x);
unsafe {
    ptr::drop_in_place(ptr);
    dealloc(ptr as *mut u8, Layout::new::<String>());
}
```

Note: This is equivalent to the following:

```rust
let x = Box::new(String::from("Hello"));
let ptr = Box::into_raw(x);
unsafe {
    drop(Box::from_raw(ptr));
}
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L1495).
