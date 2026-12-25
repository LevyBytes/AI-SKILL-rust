# `LocalKey<Cell<T>>`: `take` and `replace`

## `take`

```rust
pub fn take(&'static self) -> T
where
    T: Default,
```

`impl<T: 'static> LocalKey<Cell<T>>`. Stable since 1.73.0.

Takes the contained value, leaving `Default::default()` in its place.

This will lazily initialize the value if this thread has not referenced
this key yet.

### Panics

Panics if the key currently has its destructor running,
and it **may** panic if the destructor has previously been run for this thread.

### Examples

```rust
use std::cell::Cell;

thread_local! {
    static X: Cell<Option<i32>> = const { Cell::new(Some(1)) };
}

assert_eq!(X.take(), Some(1));
assert_eq!(X.take(), None);
```

## `replace`

```rust
pub fn replace(&'static self, value: T) -> T
```

`impl<T: 'static> LocalKey<Cell<T>>`. Stable since 1.73.0.

Replaces the contained value, returning the old value.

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

assert_eq!(X.replace(2), 1);
assert_eq!(X.replace(3), 2);
```

Source: [`local.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/local.rs#L586).
