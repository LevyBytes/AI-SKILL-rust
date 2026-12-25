# `Arc`: `increment_strong_count_in` and `decrement_strong_count_in` on a raw pointer

## `increment_strong_count_in`

```rust
pub unsafe fn increment_strong_count_in(ptr: *const T, alloc: A)
where
    A: AllocatorClone,
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Nightly-only: `allocator_ext`.

Increments the strong reference count on the `Arc<T>` associated with the
provided pointer by one.

### Safety

The pointer must have been obtained through `Arc::into_raw` and must satisfy the
same layout requirements specified in [`Arc::from_raw_in`](from-raw-in.md).
The associated `Arc` instance must be valid (i.e. the strong count must be at
least 1) for the duration of this method, and `ptr` must point to a block of memory
allocated by `alloc`.

### Examples

```rust
#![feature(allocator_ext)]

use std::sync::Arc;
use std::alloc::System;

let five = Arc::new_in(5, System);

unsafe {
    let (ptr, _alloc) = Arc::into_raw_with_allocator(five);
    Arc::increment_strong_count_in(ptr, System);

    // This assertion is deterministic because we haven't shared
    // the `Arc` between threads.
    let five = Arc::from_raw_in(ptr, System);
    assert_eq!(2, Arc::strong_count(&five));
#   // Prevent leaks for Miri.
#   Arc::decrement_strong_count_in(ptr, System);
}
```

## `decrement_strong_count_in`

```rust
pub unsafe fn decrement_strong_count_in(ptr: *const T, alloc: A)
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Nightly-only: `allocator_ext`.

Decrements the strong reference count on the `Arc<T>` associated with the
provided pointer by one.

### Safety

The pointer must have been obtained through `Arc::into_raw` and must satisfy the
same layout requirements specified in [`Arc::from_raw_in`](from-raw-in.md).
The associated `Arc` instance must be valid (i.e. the strong count must be at
least 1) when invoking this method, and `ptr` must point to a block of memory
allocated by `alloc`. This method can be used to release the final
`Arc` and backing storage, but **should not** be called after the final `Arc` has been
released.

### Examples

```rust
#![feature(allocator_ext)]

use std::sync::Arc;
use std::alloc::System;

let five = Arc::new_in(5, System);

unsafe {
    let (ptr, _alloc) = Arc::into_raw_with_allocator(five);
    Arc::increment_strong_count_in(ptr, System);

    // Those assertions are deterministic because we haven't shared
    // the `Arc` between threads.
    let five = Arc::from_raw_in(ptr, System);
    assert_eq!(2, Arc::strong_count(&five));
    Arc::decrement_strong_count_in(ptr, System);
    assert_eq!(1, Arc::strong_count(&five));
}
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L2173).
