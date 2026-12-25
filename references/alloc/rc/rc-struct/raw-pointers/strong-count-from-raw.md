# `Rc`: `strong_count_from_raw`

```rust
pub unsafe fn strong_count_from_raw(ptr: *const T) -> usize
```

`impl<T: ?Sized> Rc<T>`. Nightly-only: `arc_raw_get_strong`.

Gets the number of strong (`Rc`) pointers to the allocation behind the given raw pointer.

This method does not consume or drop the `Rc` behind this pointer.

## Safety

The pointer must point to (and have valid metadata for) the value inside a live `Rc`
allocation, such as a pointer returned by [`Rc::into_raw`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw),
[`Rc::into_raw_with_allocator`](into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw_with_allocator), or [`Rc::as_ptr`](into-raw-as-ptr-and-into-raw-with-allocator.md#as_ptr).
`T` must have the same alignment as that value.
The associated `Rc` instance must be valid (i.e. the strong count must be at
least 1) for the duration of this method.

## Examples

```rust
#![feature(arc_raw_get_strong)]
use std::rc::Rc;

let five = Rc::new(5);
let _also_five = Rc::clone(&five);
let ptr = Rc::into_raw(five);

unsafe {
    assert_eq!(2, Rc::strong_count_from_raw(ptr));

    // Convert back to an `Rc` to avoid leaking memory.
    let five = Rc::from_raw(ptr);
    assert_eq!(2, Rc::strong_count(&five));
}
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L1679).
