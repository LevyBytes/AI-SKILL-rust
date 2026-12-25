# `Cell`: `into_inner`

```rust
pub const fn into_inner(self) -> T
```

`impl<T> Cell<T>`. Stable since 1.17.0; const since 1.83.0.

Unwraps the value, consuming the cell.

## Examples

```rust
use std::cell::Cell;

let c = Cell::new(5);
let five = c.into_inner();

assert_eq!(five, 5);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L534).
