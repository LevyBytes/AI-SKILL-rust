# `Mutex`: `new`, `Default` and `From`

## `new`

```rust
pub const fn new(t: T) -> Mutex<T>
```

`impl<T> Mutex<T>`. Stable since 1.0.0; const since 1.63.0.

Creates a new mutex in an unlocked state ready for use.

### Examples

```rust
use std::sync::Mutex;

let mutex = Mutex::new(0);
```

## `From<T>` for `Mutex<T>`

```rust
impl<T> From<T> for Mutex<T> {
    fn from(t: T) -> Self;
}
```

Stable since 1.24.0.

Creates a new mutex in an unlocked state ready for use.
This is equivalent to [`Mutex::new`](#new).

## `Default` for `Mutex<T>`

```rust
impl<T: Default> Default for Mutex<T> {
    fn default() -> Mutex<T>;
}
```

Stable since 1.10.0.

Creates a `Mutex<T>`, with the `Default` value for T.

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/mutex.rs#L350).
