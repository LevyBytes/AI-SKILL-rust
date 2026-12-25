# `LocalKey<Cell<T>>`: `update`

```rust
pub fn update(&'static self, f: impl FnOnce(T) -> T)
where
    T: Copy,
```

`impl<T: 'static> LocalKey<Cell<T>>`. Stable since 1.99.0.

Updates the contained value using a function.

This will lazily initialize the value if this thread has not referenced
this key yet.

## Panics

Panics if the key currently has its destructor running,
and it **may** panic if the destructor has previously been run for this thread.

## Examples

```rust
use std::cell::Cell;

thread_local! {
    static X: Cell<i32> = const { Cell::new(5) };
}

X.update(|x| x + 1);
assert_eq!(X.get(), 6);
```

Source: [`local.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/local.rs#L644).
