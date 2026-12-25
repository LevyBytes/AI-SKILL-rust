# `Arc`: `from_raw_in`

```rust
pub unsafe fn from_raw_in(ptr: *const T, alloc: A) -> Self
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Nightly-only: `allocator_ext`.

Constructs an `Arc<T, A>` from a raw pointer.

The raw pointer must have been previously returned by a call to [`Arc<U, A>::into_raw`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw) or [`Arc<U, A>::into_raw_with_allocator`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw_with_allocator).

## Safety

* Creating a `Arc<T, A>` from a pointer other than one returned from
  [`Arc<U, A>::into_raw`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw) or [`Arc<U, A>::into_raw_with_allocator`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw_with_allocator)
  is undefined behavior.
* If `U` is sized, it must have the same size and alignment as `T`. This
  is trivially true if `U` is `T`.
* If `U` is unsized, its data pointer must have the same size and
  alignment as `T`. This is trivially true if `Arc<U, A>` was constructed
  through `Arc<T, A>` and then converted to `Arc<U, A>` through an [unsized
  coercion](../../../../language/type-system/type-coercions/unsized-coercions.md#unsized-coercions).
* Note that if `U` or `U`'s data pointer is not `T` but has the same size
  and alignment, this is basically like transmuting references of
  different types. See [`mem::transmute`](../../../../core/intrinsics/transmute/transmute-function.md) for more information
  on what restrictions apply in this case.
* The raw pointer must point to a block of memory allocated by `alloc`
* The user of `from_raw` has to make sure a specific value of `T` is only
  dropped once.

This function is unsafe because improper use may lead to memory unsafety,
even if the returned `Arc<T>` is never accessed.

## Examples

```rust
#![feature(allocator_ext)]

use std::sync::Arc;
use std::alloc::System;

let x = Arc::new_in("hello".to_owned(), System);
let (x_ptr, alloc) = Arc::into_raw_with_allocator(x);

unsafe {
    // Convert back to an `Arc` to prevent leak.
    let x = Arc::from_raw_in(x_ptr, System);
    assert_eq!(&*x, "hello");

    // Further calls to `Arc::from_raw(x_ptr)` would be memory-unsafe.
}

// The memory was freed when `x` went out of scope above, so `x_ptr` is now dangling!
```

Convert a slice back into its original array:

```rust
#![feature(allocator_ext)]

use std::sync::Arc;
use std::alloc::System;

let x: Arc<[u32], _> = Arc::new_in([1, 2, 3], System);
let x_ptr: *const [u32] = Arc::into_raw_with_allocator(x).0;

unsafe {
    let x: Arc<[u32; 3], _> = Arc::from_raw_in(x_ptr.cast::<[u32; 3]>(), System);
    assert_eq!(&*x, &[1, 2, 3]);
}
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L2015).
