# `ManuallyDrop`: `new`

```rust
#[must_use = "if you don't need the wrapper, you can use `mem::forget` instead"]
pub const fn new(value: T) -> ManuallyDrop<T>
```

`impl<T> ManuallyDrop<T>`. Stable since 1.20.0; const since 1.32.0.

Wrap a value to be manually dropped.

## Examples

```rust
use std::mem::ManuallyDrop;
let mut x = ManuallyDrop::new(String::from("Hello World!"));
x.truncate(5); // You can still safely operate on the value
assert_eq!(*x, "Hello");
// But `Drop` will not be run here
# // FIXME(https://github.com/rust-lang/miri/issues/3670):
# // use -Zmiri-disable-leak-check instead of unleaking in tests meant to leak.
# let _ = ManuallyDrop::into_inner(x);
```

Source: [`manually_drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/manually_drop.rs#L180).
