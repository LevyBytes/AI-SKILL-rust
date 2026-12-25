# `std::mem::drop` function

```rust
pub fn drop<T>(_x: T)
```

`std::mem::drop`, also `core::mem::drop`. Stable since 1.0.0; const is nightly-only: `const_destruct`.

Disposes of a value.

This effectively does nothing for types which implement `Copy`, e.g.
integers. Such values are copied and _then_ moved into the function, so the
value persists after this function call.

This function is not magic; it is literally defined as

```rust
pub fn drop<T>(_x: T) {}
```

Because `_x` is moved into the function, it is automatically [dropped](../ops/drop-trait/drop-trait.md) before
the function returns.

## Examples

Basic usage:

```rust
let v = vec![1, 2, 3];

drop(v); // explicitly drop the vector
```

Since [`RefCell`](../cell/ref-cell-struct/ref-cell-struct.md) enforces the borrow rules at runtime, `drop` can
release a [`RefCell`](../cell/ref-cell-struct/ref-cell-struct.md) borrow:

```rust
use std::cell::RefCell;

let x = RefCell::new(1);

let mut mutable_borrow = x.borrow_mut();
*mutable_borrow = 1;

drop(mutable_borrow); // relinquish the mutable borrow on this slot

let borrow = x.borrow();
println!("{}", *borrow);
```

Integers and other types implementing [`Copy`](../marker/copy-trait/copy-trait.md) are unaffected by `drop`.

```rust
# #![allow(dropping_copy_types)]
#[derive(Copy, Clone)]
struct Foo(u8);

let x = 1;
let y = Foo(2);
drop(x); // a copy of `x` is moved and dropped
drop(y); // a copy of `y` is moved and dropped

println!("x: {}, y: {}", x, y.0); // still available
```

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L1047).
