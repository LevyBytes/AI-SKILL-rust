# `Arc`: `strong_count_from_raw`

```rust
#[must_use]
pub unsafe fn strong_count_from_raw(ptr: *const T) -> usize
```

`impl<T: ?Sized> Arc<T>`. Nightly-only: `arc_raw_get_strong`.

Gets the number of strong (`Arc`) pointers to the allocation behind the given raw
pointer.

This method does not consume or drop the `Arc` behind this pointer.

## Safety

The pointer must point to (and have valid metadata for) the value inside a live `Arc`
allocation, such as a pointer returned by [`Arc::into_raw`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw),
[`Arc::into_raw_with_allocator`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw_with_allocator), or [`Arc::as_ptr`](into-raw-as-ptr-and-into-raw-with-allocator.md#as_ptr).
`T` must have the same alignment as that value.
The associated `Arc` instance must be valid (i.e. the strong count must be at
least 1) for the duration of this method.

Using this method correctly also requires extra care: another thread can change the
strong count at any time, including between calling this method and acting on the
result.

## Examples

```rust
#![feature(arc_raw_get_strong)]
use std::sync::Arc;

let five = Arc::new(5);
let _also_five = Arc::clone(&five);
let ptr = Arc::into_raw(five);

unsafe {
    // This assertion is deterministic because we haven't shared
    // the `Arc` between threads.
    assert_eq!(2, Arc::strong_count_from_raw(ptr));

    // Convert back to an `Arc` to avoid leaking memory.
    let five = Arc::from_raw(ptr);
    assert_eq!(2, Arc::strong_count(&five));
}
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L1863).
