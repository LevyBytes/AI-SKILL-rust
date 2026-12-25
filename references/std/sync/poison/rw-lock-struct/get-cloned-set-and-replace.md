# `RwLock`: `get_cloned`, `set` and `replace`

## `get_cloned`

```rust
pub fn get_cloned(&self) -> Result<T, PoisonError<()>>
where
    T: Clone,
```

`impl<T> RwLock<T>`. Nightly-only: `lock_value_accessors`.

Returns the contained value by cloning it.

### Errors

This function will return an error if the `RwLock` is poisoned. An
`RwLock` is poisoned whenever a writer panics while holding an exclusive
lock.

### Examples

```rust
#![feature(lock_value_accessors)]

use std::sync::RwLock;

let mut lock = RwLock::new(7);

assert_eq!(lock.get_cloned().unwrap(), 7);
```

## `set`

```rust
pub fn set(&self, value: T) -> Result<(), PoisonError<T>>
```

`impl<T> RwLock<T>`. Nightly-only: `lock_value_accessors`.

Sets the contained value.

### Errors

This function will return an error containing the provided `value` if
the `RwLock` is poisoned. An `RwLock` is poisoned whenever a writer
panics while holding an exclusive lock.

### Examples

```rust
#![feature(lock_value_accessors)]

use std::sync::RwLock;

let mut lock = RwLock::new(7);

assert_eq!(lock.get_cloned().unwrap(), 7);
lock.set(11).unwrap();
assert_eq!(lock.get_cloned().unwrap(), 11);
```

## `replace`

```rust
pub fn replace(&self, value: T) -> LockResult<T>
```

`impl<T> RwLock<T>`. Nightly-only: `lock_value_accessors`.

Replaces the contained value with `value`, and returns the old contained value.

### Errors

This function will return an error containing the provided `value` if
the `RwLock` is poisoned. An `RwLock` is poisoned whenever a writer
panics while holding an exclusive lock.

### Examples

```rust
#![feature(lock_value_accessors)]

use std::sync::RwLock;

let mut lock = RwLock::new(7);

assert_eq!(lock.replace(11).unwrap(), 7);
assert_eq!(lock.get_cloned().unwrap(), 11);
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L282).
