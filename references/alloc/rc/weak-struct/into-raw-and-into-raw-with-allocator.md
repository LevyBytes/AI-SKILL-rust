# `std::rc::Weak`: handing out a raw pointer with `into_raw` and `into_raw_with_allocator`

## `into_raw`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_raw(self) -> *const T
```

`impl<T: ?Sized> Weak<T>`. Stable since 1.45.0.

Consumes the `Weak<T>` and turns it into a raw pointer.

This converts the weak pointer into a raw pointer, while still preserving the ownership of
one weak reference (the weak count is not modified by this operation). It can be turned
back into the `Weak<T>` with [`from_raw`](from-raw-and-from-raw-in.md#from_raw).

The same restrictions of accessing the target of the pointer as with
[`as_ptr`](as-ptr.md) apply.

### Examples

```rust
use std::rc::{Rc, Weak};

let strong = Rc::new("hello".to_owned());
let weak = Rc::downgrade(&strong);
let raw = weak.into_raw();

assert_eq!(1, Rc::weak_count(&strong));
assert_eq!("hello", unsafe { &*raw });

drop(unsafe { Weak::from_raw(raw) });
assert_eq!(0, Rc::weak_count(&strong));
```

## `into_raw_with_allocator`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_raw_with_allocator(self) -> (*const T, A)
```

`impl<T: ?Sized, A: Allocator> Weak<T, A>`. Nightly-only: `allocator_ext`.

Consumes the `Weak<T>`, returning the wrapped pointer and allocator.

This converts the weak pointer into a raw pointer, while still preserving the ownership of
one weak reference (the weak count is not modified by this operation). It can be turned
back into the `Weak<T>` with [`from_raw_in`](from-raw-and-from-raw-in.md#from_raw_in).

The same restrictions of accessing the target of the pointer as with
[`as_ptr`](as-ptr.md) apply.

### Examples

```rust
#![feature(allocator_ext)]
use std::rc::{Rc, Weak};
use std::alloc::System;

let strong = Rc::new_in("hello".to_owned(), System);
let weak = Rc::downgrade(&strong);
let (raw, alloc) = weak.into_raw_with_allocator();

assert_eq!(1, Rc::weak_count(&strong));
assert_eq!("hello", unsafe { &*raw });

drop(unsafe { Weak::from_raw_in(raw, alloc) });
assert_eq!(0, Rc::weak_count(&strong));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L3467).
