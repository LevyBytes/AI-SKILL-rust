# `Cell`: moving the value out with `replace` and `take`

## `replace`

```rust
pub const fn replace(&self, val: T) -> T
```

`impl<T> Cell<T>`. Stable since 1.17.0; const since 1.88.0.

Replaces the contained value with `val`, and returns the old contained value.

### Examples

```rust
use std::cell::Cell;

let cell = Cell::new(5);
assert_eq!(cell.get(), 5);
assert_eq!(cell.replace(10), 5);
assert_eq!(cell.get(), 10);
```

## `take`

```rust
pub fn take(&self) -> T
where
    T: Default,
```

`impl<T: Default> Cell<T>`. Stable since 1.17.0; const is nightly-only: `const_cell_traits`.

Takes the value of the cell, leaving `Default::default()` in its place.

### Examples

```rust
use std::cell::Cell;

let c = Cell::new(5);
let five = c.take();

assert_eq!(five, 5);
assert_eq!(c.into_inner(), 0);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L513).
