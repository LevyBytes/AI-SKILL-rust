# `Mutex`: `get_cloned`, `set` and `replace`

## `get_cloned`

```rust
pub fn get_cloned(&self) -> Result<T, PoisonError<()>>
where
    T: Clone,
```

`impl<T> Mutex<T>`. Nightly-only: `lock_value_accessors`.

Returns the contained value by cloning it.

### Errors

If another user of this mutex panicked while holding the mutex, then
this call will return an error instead.

### Examples

```rust
#![feature(lock_value_accessors)]

use std::sync::Mutex;

let mut mutex = Mutex::new(7);

assert_eq!(mutex.get_cloned().unwrap(), 7);
```

## `set`

```rust
pub fn set(&self, value: T) -> Result<(), PoisonError<T>>
```

`impl<T> Mutex<T>`. Nightly-only: `lock_value_accessors`.

Sets the contained value.

### Errors

If another user of this mutex panicked while holding the mutex, then
this call will return an error containing the provided `value` instead.

### Examples

```rust
#![feature(lock_value_accessors)]

use std::sync::Mutex;

let mut mutex = Mutex::new(7);

assert_eq!(mutex.get_cloned().unwrap(), 7);
mutex.set(11).unwrap();
assert_eq!(mutex.get_cloned().unwrap(), 11);
```

## `replace`

```rust
pub fn replace(&self, value: T) -> LockResult<T>
```

`impl<T> Mutex<T>`. Nightly-only: `lock_value_accessors`.

Replaces the contained value with `value`, and returns the old contained value.

### Errors

If another user of this mutex panicked while holding the mutex, then
this call will return an error containing the provided `value` instead.

### Examples

```rust
#![feature(lock_value_accessors)]

use std::sync::Mutex;

let mut mutex = Mutex::new(7);

assert_eq!(mutex.replace(11).unwrap(), 7);
assert_eq!(mutex.get_cloned().unwrap(), 11);
```

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/mutex.rs#L373).
