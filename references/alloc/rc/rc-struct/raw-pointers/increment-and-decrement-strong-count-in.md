# `Rc`: `increment_strong_count_in` and `decrement_strong_count_in` on a raw pointer

## `increment_strong_count_in`

```rust
pub unsafe fn increment_strong_count_in(ptr: *const T, alloc: A)
where
    A: AllocatorClone,
```

`impl<T: ?Sized, A: Allocator> Rc<T, A>`. Nightly-only: `allocator_ext`.

Increments the strong reference count on the `Rc<T>` associated with the
provided pointer by one.

### Safety

The pointer must have been obtained through `Rc::into_raw` and must satisfy the
same layout requirements specified in [`Rc::from_raw_in`](from-raw-in.md).
The associated `Rc` instance must be valid (i.e. the strong count must be at
least 1) for the duration of this method, and `ptr` must point to a block of memory
allocated by `alloc`.

### Examples

```rust
#![feature(allocator_ext)]

use std::rc::Rc;
use std::alloc::System;

let five = Rc::new_in(5, System);

unsafe {
    let (ptr, _alloc) = Rc::into_raw_with_allocator(five);
    Rc::increment_strong_count_in(ptr, System);

    let five = Rc::from_raw_in(ptr, System);
    assert_eq!(2, Rc::strong_count(&five));
#   // Prevent leaks for Miri.
#   Rc::decrement_strong_count_in(ptr, System);
}
```

## `decrement_strong_count_in`

```rust
pub unsafe fn decrement_strong_count_in(ptr: *const T, alloc: A)
```

`impl<T: ?Sized, A: Allocator> Rc<T, A>`. Nightly-only: `allocator_ext`.

Decrements the strong reference count on the `Rc<T>` associated with the
provided pointer by one.

### Safety

The pointer must have been obtained through `Rc::into_raw`and must satisfy the
same layout requirements specified in [`Rc::from_raw_in`](from-raw-in.md).
The associated `Rc` instance must be valid (i.e. the strong count must be at
least 1) when invoking this method, and `ptr` must point to a block of memory
allocated by `alloc`. This method can be used to release the final `Rc` and
backing storage, but **should not** be called after the final `Rc` has been released.

### Examples

```rust
#![feature(allocator_ext)]

use std::rc::Rc;
use std::alloc::System;

let five = Rc::new_in(5, System);

unsafe {
    let (ptr, _alloc) = Rc::into_raw_with_allocator(five);
    Rc::increment_strong_count_in(ptr, System);

    let five = Rc::from_raw_in(ptr, System);
    assert_eq!(2, Rc::strong_count(&five));
    Rc::decrement_strong_count_in(ptr, System);
    assert_eq!(1, Rc::strong_count(&five));
}
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L1936).
