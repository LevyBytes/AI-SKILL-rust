# `OnceLock`: `get_or_try_init` and `get_mut_or_try_init`

## `get_or_try_init`

```rust
pub fn get_or_try_init<F, E>(&self, f: F) -> Result<&T, E>
where
    F: FnOnce() -> Result<T, E>,
```

`impl<T> OnceLock<T>`. Nightly-only: `once_cell_try`.

Gets the contents of the cell, initializing it to `f()` if
the cell was uninitialized. If the cell was uninitialized
and `f()` failed, an error is returned.

### Panics

If `f()` panics, the panic is propagated to the caller, and
the cell remains uninitialized.

It is an error to reentrantly initialize the cell from `f`.
The exact outcome is unspecified. Current implementation
deadlocks, but this may be changed to a panic in the future.

### Examples

```rust
#![feature(once_cell_try)]

use std::sync::OnceLock;

let cell = OnceLock::new();
assert_eq!(cell.get_or_try_init(|| Err(())), Err(()));
assert!(cell.get().is_none());
let value = cell.get_or_try_init(|| -> Result<i32, ()> {
    Ok(92)
});
assert_eq!(value, Ok(&92));
assert_eq!(cell.get(), Some(&92))
```

## `get_mut_or_try_init`

```rust
pub fn get_mut_or_try_init<F, E>(&mut self, f: F) -> Result<&mut T, E>
where
    F: FnOnce() -> Result<T, E>,
```

`impl<T> OnceLock<T>`. Nightly-only: `once_cell_get_mut`.

Gets the mutable reference of the contents of the cell, initializing
it to `f()` if the cell was uninitialized. If the cell was uninitialized
and `f()` failed, an error is returned.

[Never blocks, because the `OnceLock` is borrowed mutably](get-and-get-mut.md#get_mut).

### Panics

If `f()` panics, the panic is propagated to the caller, and
the cell remains uninitialized.

### Examples

```rust
#![feature(once_cell_get_mut)]

use std::sync::OnceLock;

let mut cell: OnceLock<u32> = OnceLock::new();

// Failed attempts to initialize the cell do not change its contents
assert!(cell.get_mut_or_try_init(|| "not a number!".parse()).is_err());
assert!(cell.get().is_none());

let value = cell.get_mut_or_try_init(|| "1234".parse());
assert_eq!(value, Ok(&mut 1234));
*value.unwrap() += 2;
assert_eq!(cell.get(), Some(&1236))
```

Source: [`once_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once_lock.rs#L427).
