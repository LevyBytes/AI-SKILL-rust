# `nonpoison::RwLock`: `get_cloned`, `set` and `replace`

## `get_cloned`

```rust
pub fn get_cloned(&self) -> T
where
    T: Clone,
```

`impl<T> RwLock<T>`. Nightly-only: `lock_value_accessors`.

Returns the contained value by cloning it.

### Examples

```rust
#![feature(nonpoison_rwlock)]
#![feature(lock_value_accessors)]

use std::sync::nonpoison::RwLock;

let mut lock = RwLock::new(7);

assert_eq!(lock.get_cloned(), 7);
```

## `set`

```rust
pub fn set(&self, value: T)
```

`impl<T> RwLock<T>`. Nightly-only: `lock_value_accessors`.

Sets the contained value.

### Examples

```rust
#![feature(nonpoison_rwlock)]
#![feature(lock_value_accessors)]

use std::sync::nonpoison::RwLock;

let mut lock = RwLock::new(7);

assert_eq!(lock.get_cloned(), 7);
lock.set(11);
assert_eq!(lock.get_cloned(), 11);
```

## `replace`

```rust
pub fn replace(&self, value: T) -> T
```

`impl<T> RwLock<T>`. Nightly-only: `lock_value_accessors`.

Replaces the contained value with `value`, and returns the old contained value.

### Examples

```rust
#![feature(nonpoison_rwlock)]
#![feature(lock_value_accessors)]

use std::sync::nonpoison::RwLock;

let mut lock = RwLock::new(7);

assert_eq!(lock.replace(11), 7);
assert_eq!(lock.get_cloned(), 11);
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/rwlock.rs#L226).
