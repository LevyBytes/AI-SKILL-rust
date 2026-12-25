# `Arc`: getting a raw pointer with `into_raw`, `as_ptr` and `into_raw_with_allocator`

## `into_raw`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_raw(this: Self) -> *const T
```

`impl<T: ?Sized> Arc<T>`. Stable since 1.17.0.

Consumes the `Arc`, returning the wrapped pointer.

To avoid a memory leak the pointer must be converted back to an `Arc` using
[`Arc::from_raw`](from-raw.md).

### Examples

```rust
use std::sync::Arc;

let x = Arc::new("hello".to_owned());
let x_ptr = Arc::into_raw(x);
assert_eq!(unsafe { &*x_ptr }, "hello");
# // Prevent leaks for Miri.
# drop(unsafe { Arc::from_raw(x_ptr) });
```

## `into_raw_with_allocator`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_raw_with_allocator(this: Self) -> (*const T, A)
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Nightly-only: `allocator_ext`.

Consumes the `Arc`, returning the wrapped pointer and allocator.

To avoid a memory leak the pointer must be converted back to an `Arc` using
[`Arc::from_raw_in`](from-raw-in.md).

### Examples

```rust
#![feature(allocator_ext)]
use std::sync::Arc;
use std::alloc::System;

let x = Arc::new_in("hello".to_owned(), System);
let (ptr, alloc) = Arc::into_raw_with_allocator(x);
assert_eq!(unsafe { &*ptr }, "hello");
let x = unsafe { Arc::from_raw_in(ptr, alloc) };
assert_eq!(&*x, "hello");
```

## `as_ptr`

```rust
#[must_use]
pub fn as_ptr(this: &Self) -> *const T
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Stable since 1.45.0.

Provides a raw pointer to the data.

The counts are not affected in any way and the `Arc` is not consumed. The pointer is valid for
as long as there are strong counts in the `Arc`.

### Examples

```rust
use std::sync::Arc;

let x = Arc::new("hello".to_owned());
let y = Arc::clone(&x);
let x_ptr = Arc::as_ptr(&x);
assert_eq!(x_ptr, Arc::as_ptr(&y));
assert_eq!(unsafe { &*x_ptr }, "hello");
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L1737).
