# `LazyLock`: `force` and `Deref`

## `force`

```rust
pub fn force(this: &LazyLock<T, F>) -> &T
```

`impl<T, F: FnOnce() -> T> LazyLock<T, F>`. Stable since 1.80.0.

Forces the evaluation of this lazy value and returns a reference to
result. This is equivalent to the `Deref` impl, but is explicit.

This method will block the calling thread if another initialization
routine is currently running.

### Panics

If the initialization closure panics (the one that is passed to the [`new()`](new-default-and-from.md#new) method), the
panic is propagated to the caller, and the lock becomes poisoned. This will cause all future
accesses of the lock (via [`force()`](#force) or a dereference) to panic.

### Examples

```rust
use std::sync::LazyLock;

let lazy = LazyLock::new(|| 92);

assert_eq!(LazyLock::force(&lazy), &92);
assert_eq!(&*lazy, &92);
```

## `Deref` for `LazyLock<T, F>`

```rust
impl<T, F: FnOnce() -> T> Deref for LazyLock<T, F> {
    fn deref(&self) -> &T;
}
```

Stable since 1.80.0.

Dereferences the value.

This method will block the calling thread if another initialization
routine is currently running.

### Panics

If the initialization closure panics (the one that is passed to the [`new()`](new-default-and-from.md#new) method), the
panic is propagated to the caller, and the lock becomes poisoned. This will cause all future
accesses of the lock (via [`force()`](#force) or a dereference) to panic.

Source: [`lazy_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/lazy_lock.rs#L241).
