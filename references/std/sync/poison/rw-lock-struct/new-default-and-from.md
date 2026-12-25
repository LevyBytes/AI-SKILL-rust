# `RwLock`: `new`, `Default` and `From`

## `new`

```rust
pub const fn new(t: T) -> RwLock<T>
```

`impl<T> RwLock<T>`. Stable since 1.0.0; const since 1.63.0.

Creates a new instance of an `RwLock<T>` which is unlocked.

### Examples

```rust
use std::sync::RwLock;

let lock = RwLock::new(5);
```

## `From<T>` for `RwLock<T>`

```rust
impl<T> From<T> for RwLock<T> {
    fn from(t: T) -> Self;
}
```

Stable since 1.24.0.

Creates a new instance of an `RwLock<T>` which is unlocked.
This is equivalent to [`RwLock::new`](#new).

## `Default` for `RwLock<T>`

```rust
impl<T: Default> Default for RwLock<T> {
    fn default() -> RwLock<T>;
}
```

Stable since 1.10.0.

Creates a new `RwLock<T>`, with the `Default` value for T.

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L258).
