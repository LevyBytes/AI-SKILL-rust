# `nonpoison::RwLock`: `new`, `Default` and `From`

## `new`

```rust
pub const fn new(t: T) -> RwLock<T>
```

`impl<T> RwLock<T>`. Nightly-only: `nonpoison_rwlock`.

Creates a new instance of an `RwLock<T>` which is unlocked.

### Examples

```rust
#![feature(nonpoison_rwlock)]

use std::sync::nonpoison::RwLock;

let lock = RwLock::new(5);
```

## `From<T>` for `RwLock<T>`

```rust
impl<T> From<T> for RwLock<T> {
    fn from(t: T) -> Self;
}
```

Nightly-only: `nonpoison_rwlock`.

Creates a new instance of an `RwLock<T>` which is unlocked.
This is equivalent to [`RwLock::new`](#new).

## `Default` for `RwLock<T>`

```rust
impl<T: Default> Default for RwLock<T> {
    fn default() -> RwLock<T>;
}
```

Nightly-only: `nonpoison_rwlock`.

Creates a new `RwLock<T>`, with the `Default` value for T.

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/rwlock.rs#L206).
