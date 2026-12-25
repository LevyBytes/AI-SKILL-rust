# `LazyCell`: forcing initialization with `force`, `force_mut` and dereferencing

## `force`

```rust
pub fn force(this: &LazyCell<T, F>) -> &T
```

`impl<T, F: FnOnce() -> T> LazyCell<T, F>`. Stable since 1.80.0.

Forces the evaluation of this lazy value and returns a reference to
the result.

This is equivalent to the `Deref` impl, but is explicit.

### Panics

If the initialization closure panics (the one that is passed to the [`new()`](new-default-and-from.md#new) method), the
panic is propagated to the caller, and the cell becomes poisoned. This will cause all future
accesses of the cell (via [`force()`](#force) or a dereference) to panic.

### Examples

```rust
use std::cell::LazyCell;

let lazy = LazyCell::new(|| 92);

assert_eq!(LazyCell::force(&lazy), &92);
assert_eq!(&*lazy, &92);
```

## `force_mut`

```rust
pub fn force_mut(this: &mut LazyCell<T, F>) -> &mut T
```

`impl<T, F: FnOnce() -> T> LazyCell<T, F>`. Stable since 1.94.0.

Forces the evaluation of this lazy value and returns a mutable reference to
the result.

### Panics

If the initialization closure panics (the one that is passed to the [`new()`](new-default-and-from.md#new) method), the
panic is propagated to the caller, and the cell becomes poisoned. This will cause all future
accesses of the cell (via [`force()`](#force) or a dereference) to panic.

### Examples

```rust
use std::cell::LazyCell;

let mut lazy = LazyCell::new(|| 92);

let p = LazyCell::force_mut(&mut lazy);
assert_eq!(*p, 92);
*p = 44;
assert_eq!(*lazy, 44);
```

## `Deref` for `LazyCell<T, F>`

```rust
impl<T, F: FnOnce() -> T> Deref for LazyCell<T, F> {
    fn deref(&self) -> &T;
}
```

Stable since 1.80.0.

### Panics

If the initialization closure panics (the one that is passed to the [`new()`](new-default-and-from.md#new) method), the
panic is propagated to the caller, and the cell becomes poisoned. This will cause all future
accesses of the cell (via [`force()`](#force) or a dereference) to panic.

## `DerefMut` for `LazyCell<T, F>`

```rust
impl<T, F: FnOnce() -> T> DerefMut for LazyCell<T, F> {
    fn deref_mut(&mut self) -> &mut T;
}
```

Stable since 1.89.0.

### Panics

If the initialization closure panics (the one that is passed to the [`new()`](new-default-and-from.md#new) method), the
panic is propagated to the caller, and the cell becomes poisoned. This will cause all future
accesses of the cell (via [`force()`](#force) or a dereference) to panic.

Source: [`lazy.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/lazy.rs#L138).
