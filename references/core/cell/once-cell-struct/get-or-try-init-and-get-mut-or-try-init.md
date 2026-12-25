# `OnceCell`: `get_or_try_init` and `get_mut_or_try_init`

## `get_or_try_init`

```rust
pub fn get_or_try_init<F, E>(&self, f: F) -> Result<&T, E>
where
    F: FnOnce() -> Result<T, E>,
```

`impl<T> OnceCell<T>`. Nightly-only: `once_cell_try`.

Gets the contents of the cell, initializing it to `f()` if
the cell was uninitialized. If the cell was uninitialized
and `f()` failed, an error is returned.

### Panics

If `f()` panics, the panic is propagated to the caller, and the cell
remains uninitialized.

It is an error to reentrantly initialize the cell from `f`. Doing
so results in a panic.

### Examples

```rust
#![feature(once_cell_try)]

use std::cell::OnceCell;

let cell = OnceCell::new();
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

`impl<T> OnceCell<T>`. Nightly-only: `once_cell_get_mut`.

Gets the mutable reference of the contents of the cell, initializing
it to `f()` if the cell was uninitialized. If the cell was uninitialized
and `f()` failed, an error is returned.

### Panics

If `f()` panics, the panic is propagated to the caller, and the cell
remains uninitialized.

### Examples

```rust
#![feature(once_cell_get_mut)]

use std::cell::OnceCell;

let mut cell: OnceCell<u32> = OnceCell::new();

// Failed attempts to initialize the cell do not change its contents
assert!(cell.get_mut_or_try_init(|| "not a number!".parse()).is_err());
assert!(cell.get().is_none());

let value = cell.get_mut_or_try_init(|| "1234".parse());
assert_eq!(value, Ok(&mut 1234));

let Ok(value) = value else { return; };
*value += 2;
assert_eq!(cell.get(), Some(&1236))
```

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/once.rs#L263).
