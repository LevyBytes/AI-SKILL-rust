# `OnceLock`: `get_or_init` and `get_mut_or_init`

## `get_or_init`

```rust
pub fn get_or_init<F>(&self, f: F) -> &T
where
    F: FnOnce() -> T,
```

`impl<T> OnceLock<T>`. Stable since 1.70.0.

Gets the contents of the cell, initializing it to `f()` if the cell
was uninitialized.

Many threads may call `get_or_init` concurrently with different
initializing functions, but it is guaranteed that only one function
will be executed if the function doesn't panic.

### Panics

If `f()` panics, the panic is propagated to the caller, and the cell
remains uninitialized.

It is an error to reentrantly initialize the cell from `f`. The
exact outcome is unspecified. Current implementation deadlocks, but
this may be changed to a panic in the future.

### Examples

```rust
use std::sync::OnceLock;

let cell = OnceLock::new();
let value = cell.get_or_init(|| 92);
assert_eq!(value, &92);
let value = cell.get_or_init(|| unreachable!());
assert_eq!(value, &92);
```

## `get_mut_or_init`

```rust
pub fn get_mut_or_init<F>(&mut self, f: F) -> &mut T
where
    F: FnOnce() -> T,
```

`impl<T> OnceLock<T>`. Nightly-only: `once_cell_get_mut`.

Gets the mutable reference of the contents of the cell, initializing
it to `f()` if the cell was uninitialized.

[Never blocks, because the `OnceLock` is borrowed mutably](get-and-get-mut.md#get_mut).

### Panics

If `f()` panics, the panic is propagated to the caller, and the cell
remains uninitialized.

### Examples

```rust
#![feature(once_cell_get_mut)]

use std::sync::OnceLock;

let mut cell = OnceLock::new();
let value = cell.get_mut_or_init(|| 92);
assert_eq!(*value, 92);

*value += 2;
assert_eq!(*value, 94);

let value = cell.get_mut_or_init(|| unreachable!());
assert_eq!(*value, 94);
```

Source: [`once_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once_lock.rs#L346).
