# `nonpoison::Mutex`: `get_cloned`, `set` and `replace`

## `get_cloned`

```rust
pub fn get_cloned(&self) -> T
where
    T: Clone,
```

`impl<T> Mutex<T>`. Nightly-only: `lock_value_accessors`.

Returns the contained value by cloning it.

### Examples

```rust
#![feature(nonpoison_mutex)]
#![feature(lock_value_accessors)]

use std::sync::nonpoison::Mutex;

let mut mutex = Mutex::new(7);

assert_eq!(mutex.get_cloned(), 7);
```

## `set`

```rust
pub fn set(&self, value: T)
```

`impl<T> Mutex<T>`. Nightly-only: `lock_value_accessors`.

Sets the contained value.

### Examples

```rust
#![feature(nonpoison_mutex)]
#![feature(lock_value_accessors)]

use std::sync::nonpoison::Mutex;

let mut mutex = Mutex::new(7);

assert_eq!(mutex.get_cloned(), 7);
mutex.set(11);
assert_eq!(mutex.get_cloned(), 11);
```

## `replace`

```rust
pub fn replace(&self, value: T) -> T
```

`impl<T> Mutex<T>`. Nightly-only: `lock_value_accessors`.

Replaces the contained value with `value`, and returns the old contained value.

### Examples

```rust
#![feature(nonpoison_mutex)]
#![feature(lock_value_accessors)]

use std::sync::nonpoison::Mutex;

let mut mutex = Mutex::new(7);

assert_eq!(mutex.replace(11), 7);
assert_eq!(mutex.get_cloned(), 11);
```

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/mutex.rs#L192).
