# `Cell`: `get`, `set` and `update`

## `set`

```rust
pub fn set(&self, val: T)
```

`impl<T> Cell<T>`. Stable since 1.0.0; const is nightly-only: `const_cell_traits`.

Sets the contained value.

### Examples

```rust
use std::cell::Cell;

let c = Cell::new(5);

c.set(10);
```

## `get`

```rust
pub const fn get(&self) -> T
```

`impl<T: Copy> Cell<T>`. Stable since 1.0.0; const since 1.88.0.

Returns a copy of the contained value.

### Examples

```rust
use std::cell::Cell;

let c = Cell::new(5);

let five = c.get();
```

## `update`

```rust
pub fn update(&self, f: impl FnOnce(T) -> T)
```

`impl<T: Copy> Cell<T>`. Stable since 1.88.0; const is nightly-only: `const_cell_traits`.

Updates the contained value using a function.

### Examples

```rust
use std::cell::Cell;

let c = Cell::new(5);
c.update(|x| x + 1);
assert_eq!(c.get(), 6);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L436).
