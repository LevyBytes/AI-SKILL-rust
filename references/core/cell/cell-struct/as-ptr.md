# `Cell`: `as_ptr`

```rust
pub const fn as_ptr(&self) -> *mut T
```

`impl<T: ?Sized> Cell<T>`. Stable since 1.12.0; const since 1.32.0.

Returns a raw pointer to the underlying data in this cell.

## Examples

```rust
use std::cell::Cell;

let c = Cell::new(5);

let ptr = c.as_ptr();
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L603).
