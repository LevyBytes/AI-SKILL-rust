# `LocalKey<RefCell<T>>`: `with_borrow` and `with_borrow_mut`

## `with_borrow`

```rust
pub fn with_borrow<F, R>(&'static self, f: F) -> R
where
    F: FnOnce(&T) -> R,
```

`impl<T: 'static> LocalKey<RefCell<T>>`. Stable since 1.73.0.

Acquires a reference to the contained value.

This will lazily initialize the value if this thread has not referenced
this key yet.

### Panics

Panics if the value is currently mutably borrowed.

Panics if the key currently has its destructor running,
and it **may** panic if the destructor has previously been run for this thread.

### Examples

```rust
use std::cell::RefCell;

thread_local! {
    static X: RefCell<Vec<i32>> = RefCell::new(Vec::new());
}

X.with_borrow(|v| assert!(v.is_empty()));
```

## `with_borrow_mut`

```rust
pub fn with_borrow_mut<F, R>(&'static self, f: F) -> R
where
    F: FnOnce(&mut T) -> R,
```

`impl<T: 'static> LocalKey<RefCell<T>>`. Stable since 1.73.0.

Acquires a mutable reference to the contained value.

This will lazily initialize the value if this thread has not referenced
this key yet.

### Panics

Panics if the value is currently borrowed.

Panics if the key currently has its destructor running,
and it **may** panic if the destructor has previously been run for this thread.

### Examples

```rust
use std::cell::RefCell;

thread_local! {
    static X: RefCell<Vec<i32>> = RefCell::new(Vec::new());
}

X.with_borrow_mut(|v| v.push(1));

X.with_borrow(|v| assert_eq!(*v, vec![1]));
```

Source: [`local.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/local.rs#L677).
