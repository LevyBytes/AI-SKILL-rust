# `std::mem::swap` function

```rust
pub const fn swap<T>(x: &mut T, y: &mut T)
```

`std::mem::swap`, also `core::mem::swap`. Stable since 1.0.0; const since 1.85.0.

Swaps the values at two mutable locations, without deinitializing either one.

* If you want to swap with a default or dummy value, see [`take`](take-function.md).
* If you want to swap with a passed value, returning the old value, see [`replace`](replace-function.md).

## Examples

```rust
use std::mem;

let mut x = 5;
let mut y = 42;

mem::swap(&mut x, &mut y);

assert_eq!(42, x);
assert_eq!(5, y);
```

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L832).
