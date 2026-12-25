# `nonpoison::Mutex`: `new`, `Default` and `From`

## `new`

```rust
pub const fn new(t: T) -> Mutex<T>
```

`impl<T> Mutex<T>`. Nightly-only: `nonpoison_mutex`.

Creates a new mutex in an unlocked state ready for use.

### Examples

```rust
#![feature(nonpoison_mutex)]

use std::sync::nonpoison::Mutex;

let mutex = Mutex::new(0);
```

## `From<T>` for `Mutex<T>`

```rust
impl<T> From<T> for Mutex<T> {
    fn from(t: T) -> Self;
}
```

Nightly-only: `nonpoison_mutex`.

Creates a new mutex in an unlocked state ready for use.
This is equivalent to [`Mutex::new`](#new).

## `Default` for `Mutex<T>`

```rust
impl<T: Default> Default for Mutex<T> {
    fn default() -> Mutex<T>;
}
```

Nightly-only: `nonpoison_mutex`.

Creates a `Mutex<T>`, with the `Default` value for T.

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/mutex.rs#L172).
