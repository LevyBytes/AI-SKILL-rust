# `Arc`: `increment_strong_count` and `decrement_strong_count` on a raw pointer

## `increment_strong_count`

```rust
pub unsafe fn increment_strong_count(ptr: *const T)
```

`impl<T: ?Sized> Arc<T>`. Stable since 1.51.0.

Increments the strong reference count on the `Arc<T>` associated with the
provided pointer by one.

### Safety

The pointer must have been obtained through `Arc::into_raw` and must satisfy the
same layout requirements specified in [`Arc::from_raw_in`](from-raw-in.md).
The associated `Arc` instance must be valid (i.e. the strong count must be at
least 1) for the duration of this method, and `ptr` must point to a block of memory
allocated by the global allocator.

### Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);

unsafe {
    let ptr = Arc::into_raw(five);
    Arc::increment_strong_count(ptr);

    // This assertion is deterministic because we haven't shared
    // the `Arc` between threads.
    let five = Arc::from_raw(ptr);
    assert_eq!(2, Arc::strong_count(&five));
#   // Prevent leaks for Miri.
#   Arc::decrement_strong_count(ptr);
}
```

## `decrement_strong_count`

```rust
pub unsafe fn decrement_strong_count(ptr: *const T)
```

`impl<T: ?Sized> Arc<T>`. Stable since 1.51.0.

Decrements the strong reference count on the `Arc<T>` associated with the
provided pointer by one.

### Safety

The pointer must have been obtained through `Arc::into_raw` and must satisfy the
same layout requirements specified in [`Arc::from_raw_in`](from-raw-in.md).
The associated `Arc` instance must be valid (i.e. the strong count must be at
least 1) when invoking this method, and `ptr` must point to a block of memory
allocated by the global allocator. This method can be used to release the final
`Arc` and backing storage, but **should not** be called after the final `Arc` has been
released.

### Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);

unsafe {
    let ptr = Arc::into_raw(five);
    Arc::increment_strong_count(ptr);

    // Those assertions are deterministic because we haven't shared
    // the `Arc` between threads.
    let five = Arc::from_raw(ptr);
    assert_eq!(2, Arc::strong_count(&five));
    Arc::decrement_strong_count(ptr);
    assert_eq!(1, Arc::strong_count(&five));
}
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L1776).
