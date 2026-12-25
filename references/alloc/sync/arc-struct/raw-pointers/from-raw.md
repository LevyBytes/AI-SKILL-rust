# `Arc`: `from_raw`

```rust
pub unsafe fn from_raw(ptr: *const T) -> Self
```

`impl<T: ?Sized> Arc<T>`. Stable since 1.17.0.

Constructs an `Arc<T>` from a raw pointer.

The raw pointer must have been previously returned by a call to
[`Arc<U>::into_raw`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw) or [`Arc<U>::into_raw_with_allocator`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw_with_allocator).

## Safety

* Creating a `Arc<T>` from a pointer other than one returned from
  [`Arc<U>::into_raw`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw) or [`Arc<U>::into_raw_with_allocator`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw_with_allocator)
  is undefined behavior.
* If `U` is sized, it must have the same size and alignment as `T`. This
  is trivially true if `U` is `T`.
* If `U` is unsized, its data pointer must have the same size and
  alignment as `T`. This is trivially true if `Arc<U>` was constructed
  through `Arc<T>` and then converted to `Arc<U>` through an [unsized
  coercion](../../../../language/type-system/type-coercions/unsized-coercions.md#unsized-coercions).
* Note that if `U` or `U`'s data pointer is not `T` but has the same size
  and alignment, this is basically like transmuting references of
  different types. See [`mem::transmute`](../../../../core/intrinsics/transmute/transmute-function.md) for more information
  on what restrictions apply in this case.
* The raw pointer must point to a block of memory allocated by the global allocator.
* The user of `from_raw` has to make sure a specific value of `T` is only
  dropped once.

This function is unsafe because improper use may lead to memory unsafety,
even if the returned `Arc<T>` is never accessed.

## Examples

```rust
use std::sync::Arc;

let x = Arc::new("hello".to_owned());
let x_ptr = Arc::into_raw(x);

unsafe {
    // Convert back to an `Arc` to prevent leak.
    let x = Arc::from_raw(x_ptr);
    assert_eq!(&*x, "hello");

    // Further calls to `Arc::from_raw(x_ptr)` would be memory-unsafe.
}

// The memory was freed when `x` went out of scope above, so `x_ptr` is now dangling!
```

Convert a slice back into its original array:

```rust
use std::sync::Arc;

let x: Arc<[u32]> = Arc::new([1, 2, 3]);
let x_ptr: *const [u32] = Arc::into_raw(x);

unsafe {
    let x: Arc<[u32; 3]> = Arc::from_raw(x_ptr.cast::<[u32; 3]>());
    assert_eq!(&*x, &[1, 2, 3]);
}
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L1713).
