# `OnceCell`: storing once with `set` and `try_insert`

## `set`

```rust
pub fn set(&self, value: T) -> Result<(), T>
```

`impl<T> OnceCell<T>`. Stable since 1.70.0.

Initializes the contents of the cell to `value`.

### Errors

This method returns `Ok(())` if the cell was uninitialized
and `Err(value)` if it was already initialized.

### Examples

```rust
use std::cell::OnceCell;

let cell = OnceCell::new();
assert!(cell.get().is_none());

assert_eq!(cell.set(92), Ok(()));
assert_eq!(cell.set(62), Err(62));

assert!(cell.get().is_some());
```

## `try_insert`

```rust
pub fn try_insert(&self, value: T) -> Result<&T, (&T, T)>
```

`impl<T> OnceCell<T>`. Nightly-only: `once_cell_try_insert`.

Initializes the contents of the cell to `value` if the cell was
uninitialized, then returns a reference to it.

### Errors

This method returns `Ok(&value)` if the cell was uninitialized
and `Err((&current_value, value))` if it was already initialized.

### Examples

```rust
#![feature(once_cell_try_insert)]

use std::cell::OnceCell;

let cell = OnceCell::new();
assert!(cell.get().is_none());

assert_eq!(cell.try_insert(92), Ok(&92));
assert_eq!(cell.try_insert(62), Err((&92, 62)));

assert!(cell.get().is_some());
```

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/once.rs#L117).
