# `RefCell`: `replace`, `replace_with` and `take`

## `replace`

```rust
pub fn replace(&self, t: T) -> T
```

`impl<T> RefCell<T>`. Stable since 1.24.0; const is nightly-only: `const_ref_cell`.

Replaces the wrapped value with a new one, returning the old value,
without deinitializing either one.

This function corresponds to [`std::mem::replace`](../../mem/replace-function.md).

### Panics

Panics if the value is currently borrowed.

### Examples

```rust
use std::cell::RefCell;
let cell = RefCell::new(5);
let old_value = cell.replace(6);
assert_eq!(old_value, 5);
assert_eq!(cell, RefCell::new(6));
```

## `replace_with`

```rust
pub fn replace_with<F: FnOnce(&mut T) -> T>(&self, f: F) -> T
```

`impl<T> RefCell<T>`. Stable since 1.35.0.

Replaces the wrapped value with a new one computed from `f`, returning
the old value, without deinitializing either one.

### Panics

Panics if the value is currently borrowed.

### Examples

```rust
use std::cell::RefCell;
let cell = RefCell::new(5);
let old_value = cell.replace_with(|&mut old| old + 1);
assert_eq!(old_value, 5);
assert_eq!(cell, RefCell::new(6));
```

## `take`

```rust
pub fn take(&self) -> T
```

`impl<T: Default> RefCell<T>`. Stable since 1.50.0.

Takes the wrapped value, leaving `Default::default()` in its place.

### Panics

Panics if the value is currently borrowed.

### Examples

```rust
use std::cell::RefCell;

let c = RefCell::new(5);
let five = c.take();

assert_eq!(five, 5);
assert_eq!(c.into_inner(), 0);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1028).
