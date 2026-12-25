# `nonpoison::Mutex`: `into_inner`, `get_mut` and `data_ptr`

## `into_inner`

```rust
pub fn into_inner(self) -> T
where
    T: Sized,
```

`impl<T: ?Sized> Mutex<T>`. Nightly-only: `nonpoison_mutex`.

Consumes this mutex, returning the underlying data.

### Examples

```rust
#![feature(nonpoison_mutex)]

use std::sync::nonpoison::Mutex;

let mutex = Mutex::new(0);
assert_eq!(mutex.into_inner(), 0);
```

## `get_mut`

```rust
pub fn get_mut(&mut self) -> &mut T
```

`impl<T: ?Sized> Mutex<T>`. Nightly-only: `nonpoison_mutex`.

Returns a mutable reference to the underlying data.

Since this call borrows the `Mutex` mutably, no actual locking needs to
take place -- the mutable borrow statically guarantees no locks exist.

### Examples

```rust
#![feature(nonpoison_mutex)]

use std::sync::nonpoison::Mutex;

let mut mutex = Mutex::new(0);
*mutex.get_mut() = 10;
assert_eq!(*mutex.lock(), 10);
```

## `data_ptr`

```rust
pub const fn data_ptr(&self) -> *mut T
```

`impl<T: ?Sized> Mutex<T>`. Nightly-only: `mutex_data_ptr`.

Returns a raw pointer to the underlying data.

The returned pointer is always non-null and properly aligned, but it is
the user's responsibility to ensure that any reads and writes through it
are properly synchronized to avoid data races, and that it is not read
or written through after the mutex is dropped.

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/mutex.rs#L340).
