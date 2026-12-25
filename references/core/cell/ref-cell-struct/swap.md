# `RefCell`: `swap`

```rust
pub fn swap(&self, other: &Self)
```

`impl<T> RefCell<T>`. Stable since 1.24.0; const is nightly-only: `const_ref_cell`.

Swaps the wrapped value of `self` with the wrapped value of `other`,
without deinitializing either one.

This function corresponds to [`std::mem::swap`](../../mem/swap-function.md).

## Panics

Panics if the value in either `RefCell` is currently borrowed, or
if `self` and `other` point to the same `RefCell`.

## Examples

```rust
use std::cell::RefCell;
let c = RefCell::new(5);
let d = RefCell::new(6);
c.swap(&d);
assert_eq!(c, RefCell::new(6));
assert_eq!(d, RefCell::new(5));
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1082).
