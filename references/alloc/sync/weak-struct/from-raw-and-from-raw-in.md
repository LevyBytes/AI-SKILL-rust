# `std::sync::Weak`: taking back a raw pointer with `from_raw` and `from_raw_in`

## `from_raw`

```rust
pub unsafe fn from_raw(ptr: *const T) -> Self
```

`impl<T: ?Sized> Weak<T>`. Stable since 1.45.0.

Converts a raw pointer previously created by [`into_raw`](into-raw-and-into-raw-with-allocator.md#into_raw) back into `Weak<T>`.

This can be used to safely get a strong reference (by calling [`upgrade`](upgrade.md)
later) or to deallocate the weak count by dropping the `Weak<T>`.

It takes ownership of one weak reference (with the exception of pointers created by [`new`](new-new-in-and-allocator.md#new),
as these don't own anything; the method still works on them).

### Safety

The pointer must have originated from the [`into_raw`](into-raw-and-into-raw-with-allocator.md#into_raw) and must still own its potential
weak reference, and must point to a block of memory allocated by global allocator.

It is allowed for the strong count to be 0 at the time of calling this. Nevertheless, this
takes ownership of one weak reference currently represented as a raw pointer (the weak
count is not modified by this operation) and therefore it must be paired with a previous
call to [`into_raw`](into-raw-and-into-raw-with-allocator.md#into_raw).

### Examples

```rust
use std::sync::{Arc, Weak};

let strong = Arc::new("hello".to_owned());

let raw_1 = Arc::downgrade(&strong).into_raw();
let raw_2 = Arc::downgrade(&strong).into_raw();

assert_eq!(2, Arc::weak_count(&strong));

assert_eq!("hello", &*unsafe { Weak::from_raw(raw_1) }.upgrade().unwrap());
assert_eq!(1, Arc::weak_count(&strong));

drop(strong);

// Decrement the last weak count.
assert!(unsafe { Weak::from_raw(raw_2) }.upgrade().is_none());
```

## `from_raw_in`

```rust
pub unsafe fn from_raw_in(ptr: *const T, alloc: A) -> Self
```

`impl<T: ?Sized, A: Allocator> Weak<T, A>`. Nightly-only: `allocator_ext`.

Converts a raw pointer previously created by [`into_raw`](into-raw-and-into-raw-with-allocator.md#into_raw) back into `Weak<T>` in the provided
allocator.

This can be used to safely get a strong reference (by calling [`upgrade`](upgrade.md)
later) or to deallocate the weak count by dropping the `Weak<T>`.

It takes ownership of one weak reference (with the exception of pointers created by [`new`](new-new-in-and-allocator.md#new),
as these don't own anything; the method still works on them).

### Safety

The pointer must have originated from the [`into_raw`](into-raw-and-into-raw-with-allocator.md#into_raw) and must still own its potential
weak reference, and must point to a block of memory allocated by `alloc`.

It is allowed for the strong count to be 0 at the time of calling this. Nevertheless, this
takes ownership of one weak reference currently represented as a raw pointer (the weak
count is not modified by this operation) and therefore it must be paired with a previous
call to [`into_raw`](into-raw-and-into-raw-with-allocator.md#into_raw).

### Examples

```rust
use std::sync::{Arc, Weak};

let strong = Arc::new("hello".to_owned());

let raw_1 = Arc::downgrade(&strong).into_raw();
let raw_2 = Arc::downgrade(&strong).into_raw();

assert_eq!(2, Arc::weak_count(&strong));

assert_eq!("hello", &*unsafe { Weak::from_raw(raw_1) }.upgrade().unwrap());
assert_eq!(1, Arc::weak_count(&strong));

drop(strong);

// Decrement the last weak count.
assert!(unsafe { Weak::from_raw(raw_2) }.upgrade().is_none());
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L3210).
