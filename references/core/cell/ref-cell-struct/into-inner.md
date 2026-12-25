# `RefCell`: `into_inner`

```rust
pub const fn into_inner(self) -> T
```

`impl<T> RefCell<T>`. Stable since 1.0.0; const since 1.83.0.

Consumes the `RefCell`, returning the wrapped value.

## Examples

```rust
use std::cell::RefCell;

let c = RefCell::new(5);

let five = c.into_inner();
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L998).
