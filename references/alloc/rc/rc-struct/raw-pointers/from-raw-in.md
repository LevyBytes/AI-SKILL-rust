# `Rc`: `from_raw_in`

```rust
pub unsafe fn from_raw_in(ptr: *const T, alloc: A) -> Self
```

`impl<T: ?Sized, A: Allocator> Rc<T, A>`. Nightly-only: `allocator_ext`.

Constructs an `Rc<T, A>` from a raw pointer in the provided allocator.

The raw pointer must have been previously returned by a call to [`Rc<U, A>::into_raw`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw) or [`Rc<U, A>::into_raw_with_allocator`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw_with_allocator).

## Safety

* Creating a `Rc<T, A>` from a pointer other than one returned from
  [`Rc<U, A>::into_raw`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw) or [`Rc<U, A>::into_raw_with_allocator`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw_with_allocator)
  is undefined behavior.
* If `U` is sized, it must have the same size and alignment as `T`. This
  is trivially true if `U` is `T`.
* If `U` is unsized, its data pointer must have the same size and
  alignment as `T`. This is trivially true if `Rc<U, A>` was constructed
  through `Rc<T, A>` and then converted to `Rc<U, A>` through an [unsized
  coercion](../../../../language/type-system/type-coercions/unsized-coercions.md#unsized-coercions).
* Note that if `U` or `U`'s data pointer is not `T` but has the same size
  and alignment, this is basically like transmuting references of
  different types. See [`mem::transmute`](../../../../core/intrinsics/transmute/transmute-function.md) for more information
  on what restrictions apply in this case.
* The raw pointer must point to a block of memory allocated by `alloc`
* The user of `from_raw` has to make sure a specific value of `T` is only
  dropped once.

This function is unsafe because improper use may lead to memory unsafety,
even if the returned `Rc<T, A>` is never accessed.

## Examples

```rust
#![feature(allocator_ext)]

use std::rc::Rc;
use std::alloc::System;

let x = Rc::new_in("hello".to_owned(), System);
let (x_ptr, _alloc) = Rc::into_raw_with_allocator(x);

unsafe {
    // Convert back to an `Rc` to prevent leak.
    let x = Rc::from_raw_in(x_ptr, System);
    assert_eq!(&*x, "hello");

    // Further calls to `Rc::from_raw(x_ptr)` would be memory-unsafe.
}

// The memory was freed when `x` went out of scope above, so `x_ptr` is now dangling!
```

Convert a slice back into its original array:

```rust
#![feature(allocator_ext)]

use std::rc::Rc;
use std::alloc::System;

let x: Rc<[u32], _> = Rc::new_in([1, 2, 3], System);
let x_ptr: *const [u32] = Rc::into_raw_with_allocator(x).0;

unsafe {
    let x: Rc<[u32; 3], _> = Rc::from_raw_in(x_ptr.cast::<[u32; 3]>(), System);
    assert_eq!(&*x, &[1, 2, 3]);
}
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L1829).
