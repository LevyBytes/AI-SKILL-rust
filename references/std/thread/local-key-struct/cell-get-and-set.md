# `LocalKey<Cell<T>>`: `get` and `set`

## `set`

```rust
pub fn set(&'static self, value: T)
```

`impl<T: 'static> LocalKey<Cell<T>>`. Stable since 1.73.0.

Sets or initializes the contained value.

Unlike the other methods, this will *not* run the lazy initializer of
the thread local. Instead, it will be directly initialized with the
given value if it wasn't initialized yet.

### Panics

Panics if the key currently has its destructor running,
and it **may** panic if the destructor has previously been run for this thread.

### Examples

```rust
use std::cell::Cell;

thread_local! {
    static X: Cell<i32> = panic!("!");
}

// Calling X.get() here would result in a panic.

X.set(123); // But X.set() is fine, as it skips the initializer above.

assert_eq!(X.get(), 123);
```

## `get`

```rust
pub fn get(&'static self) -> T
where
    T: Copy,
```

`impl<T: 'static> LocalKey<Cell<T>>`. Stable since 1.73.0.

Returns a copy of the contained value.

This will lazily initialize the value if this thread has not referenced
this key yet.

### Panics

Panics if the key currently has its destructor running,
and it **may** panic if the destructor has previously been run for this thread.

### Examples

```rust
use std::cell::Cell;

thread_local! {
    static X: Cell<i32> = const { Cell::new(1) };
}

assert_eq!(X.get(), 1);
```

Source: [`local.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/local.rs#L523).
