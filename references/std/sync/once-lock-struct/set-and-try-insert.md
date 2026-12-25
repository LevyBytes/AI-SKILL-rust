# `OnceLock`: `set` and `try_insert`

## `set`

```rust
pub fn set(&self, value: T) -> Result<(), T>
```

`impl<T> OnceLock<T>`. Stable since 1.70.0.

Initializes the contents of the cell to `value`.

May block if another thread is currently attempting to initialize the cell. The cell is
guaranteed to contain a value when `set` returns, though not necessarily the one provided.

Returns `Ok(())` if the cell was uninitialized and
`Err(value)` if the cell was already initialized.

### Examples

```rust
use std::sync::OnceLock;

static CELL: OnceLock<i32> = OnceLock::new();

fn main() {
    assert!(CELL.get().is_none());

    std::thread::spawn(|| {
        assert_eq!(CELL.set(92), Ok(()));
    }).join().unwrap();

    assert_eq!(CELL.set(62), Err(62));
    assert_eq!(CELL.get(), Some(&92));
}
```

## `try_insert`

```rust
pub fn try_insert(&self, value: T) -> Result<&T, (&T, T)>
```

`impl<T> OnceLock<T>`. Nightly-only: `once_cell_try_insert`.

Initializes the contents of the cell to `value` if the cell was uninitialized,
then returns a reference to it.

May block if another thread is currently attempting to initialize the cell. The cell is
guaranteed to contain a value when `try_insert` returns, though not necessarily the
one provided.

Returns `Ok(&value)` if the cell was uninitialized and
`Err((&current_value, value))` if it was already initialized.

### Examples

```rust
#![feature(once_cell_try_insert)]

use std::sync::OnceLock;

static CELL: OnceLock<i32> = OnceLock::new();

fn main() {
    assert!(CELL.get().is_none());

    std::thread::spawn(|| {
        assert_eq!(CELL.try_insert(92), Ok(&92));
    }).join().unwrap();

    assert_eq!(CELL.try_insert(62), Err((&92, 62)));
    assert_eq!(CELL.get(), Some(&92));
}
```

Source: [`once_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once_lock.rs#L267).
