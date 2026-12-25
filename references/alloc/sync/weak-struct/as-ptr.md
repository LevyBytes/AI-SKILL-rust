# `std::sync::Weak`: `as_ptr`

```rust
#[must_use]
pub fn as_ptr(&self) -> *const T
```

`impl<T: ?Sized, A: Allocator> Weak<T, A>`. Stable since 1.45.0.

Returns a raw pointer to the object `T` pointed to by this `Weak<T>`.

The pointer is valid only if there are some strong references. The pointer may be dangling,
unaligned or even [`null`](../../../core/ptr/null-and-null-mut.md) otherwise.

## Examples

```rust
use std::sync::Arc;
use std::ptr;

let strong = Arc::new("hello".to_owned());
let weak = Arc::downgrade(&strong);
// Both point to the same object
assert!(ptr::eq(&*strong, weak.as_ptr()));
// The strong here keeps it alive, so we can still access the object.
assert_eq!("hello", unsafe { &*weak.as_ptr() });

drop(strong);
// But not any more. We can do weak.as_ptr(), but accessing the pointer would lead to
// undefined behavior.
// assert_eq!("hello", unsafe { &*weak.as_ptr() });
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L3284).
