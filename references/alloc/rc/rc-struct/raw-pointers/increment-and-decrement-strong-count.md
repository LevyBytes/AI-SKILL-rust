# `Rc`: `increment_strong_count` and `decrement_strong_count` on a raw pointer

## `increment_strong_count`

```rust
pub unsafe fn increment_strong_count(ptr: *const T)
```

`impl<T: ?Sized> Rc<T>`. Stable since 1.53.0.

Increments the strong reference count on the `Rc<T>` associated with the
provided pointer by one.

### Safety

The pointer must have been obtained through [`Rc::into_raw`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw) and must satisfy the
same layout requirements specified in [`Rc::from_raw_in`](from-raw-in.md).
The associated `Rc` instance must be valid (i.e. the strong count must be at
least 1) for the duration of this method, and `ptr` must point to a block of memory
allocated by the global allocator.

### Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);

unsafe {
    let ptr = Rc::into_raw(five);
    Rc::increment_strong_count(ptr);

    let five = Rc::from_raw(ptr);
    assert_eq!(2, Rc::strong_count(&five));
#   // Prevent leaks for Miri.
#   Rc::decrement_strong_count(ptr);
}
```

## `decrement_strong_count`

```rust
pub unsafe fn decrement_strong_count(ptr: *const T)
```

`impl<T: ?Sized> Rc<T>`. Stable since 1.53.0.

Decrements the strong reference count on the `Rc<T>` associated with the
provided pointer by one.

### Safety

The pointer must have been obtained through `Rc::into_raw` and must satisfy the
same layout requirements specified in [`Rc::from_raw_in`](from-raw-in.md).
The associated `Rc` instance must be valid (i.e. the strong count must be at
least 1) when invoking this method, and `ptr` must point to a block of memory
allocated by the global allocator. This method can be used to release the final `Rc` and
backing storage, but **should not** be called after the final `Rc` has been released.

### Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);

unsafe {
    let ptr = Rc::into_raw(five);
    Rc::increment_strong_count(ptr);

    let five = Rc::from_raw(ptr);
    assert_eq!(2, Rc::strong_count(&five));
    Rc::decrement_strong_count(ptr);
    assert_eq!(1, Rc::strong_count(&five));
}
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L1603).
