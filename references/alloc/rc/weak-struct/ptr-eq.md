# `std::rc::Weak`: `ptr_eq`

```rust
#[must_use]
pub fn ptr_eq(&self, other: &Self) -> bool
```

`impl<T: ?Sized, A: Allocator> Weak<T, A>`. Stable since 1.39.0.

Returns `true` if the two `Weak`s point to the same allocation similar to [`ptr::eq`](../../../core/ptr/eq-and-addr-eq.md), or if
both don't point to any allocation (because they were created with `Weak::new()`). However,
this function ignores the metadata of  `dyn Trait` pointers.

## Notes

Since this compares pointers it means that `Weak::new()` will equal each
other, even though they don't point to any allocation.

## Examples

```rust
use std::rc::Rc;

let first_rc = Rc::new(5);
let first = Rc::downgrade(&first_rc);
let second = Rc::downgrade(&first_rc);

assert!(first.ptr_eq(&second));

let third_rc = Rc::new(5);
let third = Rc::downgrade(&third_rc);

assert!(!first.ptr_eq(&third));
```

Comparing `Weak::new`.

```rust
use std::rc::{Rc, Weak};

let first = Weak::new();
let second = Weak::new();
assert!(first.ptr_eq(&second));

let third_rc = Rc::new(());
let third = Rc::downgrade(&third_rc);
assert!(!first.ptr_eq(&third));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L3760).
