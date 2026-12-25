# `Box`: `into_raw_with_allocator`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_raw_with_allocator(b: Self) -> (*mut T, A)
```

`impl<T: ?Sized, A: Allocator> Box<T, A>`. Stable since 1.100.0; const is nightly-only: `const_heap`.

Consumes the `Box`, returning a wrapped raw pointer and the allocator.

The pointer will be properly aligned and non-null.

After calling this function, the caller is responsible for the
memory previously managed by the `Box`. In particular, the
caller should properly destroy `T` and release the memory, taking
into account the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) used by `Box`. The easiest way to
do this is to convert the raw pointer back into a `Box` with the
[`Box::from_raw_in`](from-raw-in.md) function, allowing the `Box` destructor to perform
the cleanup.

[When the pointer may be passed to `deallocate` by hand](into-raw.md).

Note: this is an associated function, which means that you have
to call it as `Box::into_raw_with_allocator(b)` instead of `b.into_raw_with_allocator()`. This
is so that there is no conflict with a method on the inner type.

## Examples

Converting the raw pointer back into a `Box` with [`Box::from_raw_in`](from-raw-in.md)
for automatic cleanup:

```rust
use std::alloc::System;

let x = Box::new_in(String::from("Hello"), System);
let (ptr, alloc) = Box::into_raw_with_allocator(x);
let x = unsafe { Box::from_raw_in(ptr, alloc) };
```

Manual cleanup by explicitly running the destructor and deallocating
the memory:

```rust
use std::alloc::{Allocator, Layout, System};
use std::ptr::{self, NonNull};

let x = Box::new_in(String::from("Hello"), System);
let (ptr, alloc) = Box::into_raw_with_allocator(x);
unsafe {
    ptr::drop_in_place(ptr);
    let non_null = NonNull::new_unchecked(ptr);
    alloc.deallocate(non_null.cast(), Layout::new::<String>());
}
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L1746).
