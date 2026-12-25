# `OnceCell`: moving the value out with `take` and `into_inner`

## `into_inner`

```rust
pub const fn into_inner(self) -> Option<T>
```

`impl<T> OnceCell<T>`. Stable since 1.70.0; const since 1.83.0.

Consumes the cell, returning the wrapped value.

Returns `None` if the cell was uninitialized.

### Examples

```rust
use std::cell::OnceCell;

let cell: OnceCell<String> = OnceCell::new();
assert_eq!(cell.into_inner(), None);

let cell = OnceCell::new();
let _ = cell.set("hello".to_owned());
assert_eq!(cell.into_inner(), Some("hello".to_owned()));
```

## `take`

```rust
pub fn take(&mut self) -> Option<T>
```

`impl<T> OnceCell<T>`. Stable since 1.70.0.

Takes the value out of this `OnceCell`, moving it back to an uninitialized state.

Has no effect and returns `None` if the `OnceCell` is uninitialized.

Safety is guaranteed by requiring a mutable reference.

### Examples

```rust
use std::cell::OnceCell;

let mut cell: OnceCell<String> = OnceCell::new();
assert_eq!(cell.take(), None);

let mut cell = OnceCell::new();
let _ = cell.set("hello".to_owned());
assert_eq!(cell.take(), Some("hello".to_owned()));
assert_eq!(cell.get(), None);
```

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/once.rs#L348).
