# `LazyLock`: `force_mut` and `DerefMut`

## `force_mut`

```rust
pub fn force_mut(this: &mut LazyLock<T, F>) -> &mut T
```

`impl<T, F: FnOnce() -> T> LazyLock<T, F>`. Stable since 1.94.0.

Forces the evaluation of this lazy value and returns a mutable reference to
the result.

### Panics

If the initialization closure panics (the one that is passed to the [`new()`](new-default-and-from.md#new) method), the
panic is propagated to the caller, and the lock becomes poisoned. This will cause all future
accesses of the lock (via [`force()`](force-and-deref.md#force) or a dereference) to panic.

### Examples

```rust
use std::sync::LazyLock;

let mut lazy = LazyLock::new(|| 92);

let p = LazyLock::force_mut(&mut lazy);
assert_eq!(*p, 92);
*p = 44;
assert_eq!(*lazy, 44);
```

## `DerefMut` for `LazyLock<T, F>`

```rust
impl<T, F: FnOnce() -> T> DerefMut for LazyLock<T, F> {
    fn deref_mut(&mut self) -> &mut T;
}
```

Stable since 1.89.0.

### Panics

If the initialization closure panics (the one that is passed to the [`new()`](new-default-and-from.md#new) method), the
panic is propagated to the caller, and the lock becomes poisoned. This will cause all future
accesses of the lock (via [`force()`](force-and-deref.md#force) or a dereference) to panic.

Source: [`lazy_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/lazy_lock.rs#L177).
