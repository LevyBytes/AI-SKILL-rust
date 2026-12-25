# `LocalKey<RefCell<T>>`: `take` and `replace`

## `take` for `LocalKey<RefCell<T>>`

```rust
pub fn take(&'static self) -> T
where
    T: Default,
```

`impl<T: 'static> LocalKey<RefCell<T>>`. Stable since 1.73.0.

Takes the contained value, leaving `Default::default()` in its place.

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

let a = X.take();

assert_eq!(a, vec![1]);

X.with_borrow(|v| assert!(v.is_empty()));
```

## `replace` for `LocalKey<RefCell<T>>`

```rust
pub fn replace(&'static self, value: T) -> T
```

`impl<T: 'static> LocalKey<RefCell<T>>`. Stable since 1.73.0.

Replaces the contained value, returning the old value.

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

let prev = X.replace(vec![1, 2, 3]);
assert!(prev.is_empty());

X.with_borrow(|v| assert_eq!(*v, vec![1, 2, 3]));
```

Source: [`local.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/local.rs#L787).
