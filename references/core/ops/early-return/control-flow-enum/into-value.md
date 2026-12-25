# `ControlFlow`: `into_value`

```rust
pub const fn into_value(self) -> T
```

`impl<T> ControlFlow<T, T>`. Nightly-only: `control_flow_into_value`.

Extracts the value `T` that is wrapped by `ControlFlow<T, T>`.

## Examples

```rust
#![feature(control_flow_into_value)]
use std::ops::ControlFlow;

assert_eq!(ControlFlow::<i32, i32>::Break(1024).into_value(), 1024);
assert_eq!(ControlFlow::<i32, i32>::Continue(512).into_value(), 512);
```

Source: [`control_flow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/control_flow.rs#L417).
