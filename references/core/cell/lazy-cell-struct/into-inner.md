# `LazyCell`: `into_inner`

```rust
pub const fn into_inner(this: Self) -> Result<T, F>
```

`impl<T, F: FnOnce() -> T> LazyCell<T, F>`. Nightly-only: `lazy_cell_into_inner`; const is nightly-only: `lazy_cell_into_inner`.

Consumes this `LazyCell` returning the stored value.

Returns `Ok(value)` if `Lazy` is initialized and `Err(f)` otherwise.

## Panics

Panics if the cell is poisoned.

## Examples

```rust
#![feature(lazy_cell_into_inner)]

use std::cell::LazyCell;

let hello = "Hello, World!".to_string();

let lazy = LazyCell::new(|| hello.to_uppercase());

assert_eq!(&*lazy, "HELLO, WORLD!");
assert_eq!(LazyCell::into_inner(lazy).ok(), Some("HELLO, WORLD!".to_string()));
```

Source: [`lazy.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/lazy.rs#L103).
