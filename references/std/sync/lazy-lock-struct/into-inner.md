# `LazyLock`: `into_inner`

```rust
pub fn into_inner(this: Self) -> Result<T, F>
```

`impl<T, F: FnOnce() -> T> LazyLock<T, F>`. Nightly-only: `lazy_cell_into_inner`.

Consumes this `LazyLock` returning the stored value.

Returns `Ok(value)` if `Lazy` is initialized and `Err(f)` otherwise.

## Panics

Panics if the lock is poisoned.

## Examples

```rust
#![feature(lazy_cell_into_inner)]

use std::sync::LazyLock;

let hello = "Hello, World!".to_string();

let lazy = LazyLock::new(|| hello.to_uppercase());

assert_eq!(&*lazy, "HELLO, WORLD!");
assert_eq!(LazyLock::into_inner(lazy).ok(), Some("HELLO, WORLD!".to_string()));
```

Source: [`lazy_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/lazy_lock.rs#L131).
