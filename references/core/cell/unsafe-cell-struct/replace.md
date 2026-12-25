# `UnsafeCell`: `replace`

```rust
pub const unsafe fn replace(&self, value: T) -> T
```

`impl<T> UnsafeCell<T>`. Stable since 1.100.0; const since 1.100.0.

Replace the value in this `UnsafeCell` and return the old value.

## Safety

The caller must take care to avoid aliasing and data races.

- It is Undefined Behavior to allow calls to race with
  any other access to the wrapped value.
- It is Undefined Behavior to call this while any other
  reference(s) to the wrapped value are alive.

## Examples

```rust
use std::cell::UnsafeCell;

let uc = UnsafeCell::new(5);

let old = unsafe { uc.replace(10) };
assert_eq!(old, 5);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2382).
