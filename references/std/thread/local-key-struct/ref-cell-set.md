# `LocalKey<RefCell<T>>`: `set`

```rust
pub fn set(&'static self, value: T)
```

`impl<T: 'static> LocalKey<RefCell<T>>`. Stable since 1.73.0.

Sets or initializes the contained value.

Unlike the other methods, this will *not* run the lazy initializer of
the thread local. Instead, it will be directly initialized with the
given value if it wasn't initialized yet.

## Panics

Panics if the value is currently borrowed.

Panics if the key currently has its destructor running,
and it **may** panic if the destructor has previously been run for this thread.

## Examples

```rust
use std::cell::RefCell;

thread_local! {
    static X: RefCell<Vec<i32>> = panic!("!");
}

// Calling X.with() here would result in a panic.

X.set(vec![1, 2, 3]); // But X.set() is fine, as it skips the initializer above.

X.with_borrow(|v| assert_eq!(*v, vec![1, 2, 3]));
```

Source: [`local.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/local.rs#L746).
