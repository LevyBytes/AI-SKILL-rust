# `RefCell`: `as_ptr`

```rust
pub fn as_ptr(&self) -> *mut T
```

`impl<T: ?Sized> RefCell<T>`. Stable since 1.12.0; const is nightly-only: `const_ref_cell`.

Returns a raw pointer to the underlying data in this cell.

## Examples

```rust
use std::cell::RefCell;

let c = RefCell::new(5);

let ptr = c.as_ptr();
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1295).
