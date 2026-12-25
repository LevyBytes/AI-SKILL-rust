# `OnceLock`: `get_unchecked` and `get_unchecked_mut`

## `get_unchecked`

```rust
pub unsafe fn get_unchecked(&self) -> &T
```

`impl<T> OnceLock<T>`. Nightly-only: `once_lazy_lock_get_unchecked`.

Returns a reference to the value in the `OnceLock` without checking
whether it has been initialized.

### Safety

The `OnceLock` must be initialized before calling this function.

### Examples

```rust
#![feature(once_lazy_lock_get_unchecked)]

use std::sync::OnceLock;

let cell = OnceLock::new();
cell.set(42).unwrap();

let value = unsafe { cell.get_unchecked() };
assert_eq!(*value, 42);
```

## `get_unchecked_mut`

```rust
pub unsafe fn get_unchecked_mut(&mut self) -> &mut T
```

`impl<T> OnceLock<T>`. Nightly-only: `once_lazy_lock_get_unchecked`.

Returns a mutable reference to the value in the `OnceLock` without
checking whether it has been initialized.

### Safety

The `OnceLock` must be initialized before calling this function.

### Examples

```rust
#![feature(once_lazy_lock_get_unchecked)]

use std::sync::OnceLock;

let mut cell = OnceLock::new();
cell.set(42).unwrap();

let value = unsafe { cell.get_unchecked_mut() };
*value = 100;

assert_eq!(*cell.get().unwrap(), 100);
```

Source: [`once_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once_lock.rs#L610).
