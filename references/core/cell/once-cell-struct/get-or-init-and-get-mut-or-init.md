# `OnceCell`: `get_or_init` and `get_mut_or_init`

## `get_or_init`

```rust
pub fn get_or_init<F>(&self, f: F) -> &T
where
    F: FnOnce() -> T,
```

`impl<T> OnceCell<T>`. Stable since 1.70.0.

Gets the contents of the cell, initializing it to `f()`
if the cell was uninitialized.

### Panics

If `f()` panics, the panic is propagated to the caller, and the cell
remains uninitialized.

It is an error to reentrantly initialize the cell from `f`. Doing
so results in a panic.

### Examples

```rust
use std::cell::OnceCell;

let cell = OnceCell::new();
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

`impl<T> OnceCell<T>`. Nightly-only: `once_cell_get_mut`.

Gets the mutable reference of the contents of the cell,
initializing it to `f()` if the cell was uninitialized.

### Panics

If `f()` panics, the panic is propagated to the caller, and the cell
remains uninitialized.

### Examples

```rust
#![feature(once_cell_get_mut)]

use std::cell::OnceCell;

let mut cell = OnceCell::new();
let value = cell.get_mut_or_init(|| 92);
assert_eq!(*value, 92);

*value += 2;
assert_eq!(*value, 94);

let value = cell.get_mut_or_init(|| unreachable!());
assert_eq!(*value, 94);
```

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/once.rs#L188).
