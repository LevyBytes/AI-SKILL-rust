# `ControlFlow`: `is_break` and `is_continue`

## `is_break`

```rust
pub const fn is_break(&self) -> bool
```

`impl<B, C> ControlFlow<B, C>`. Stable since 1.59.0; const since 1.95.0.

Returns `true` if this is a `Break` variant.

### Examples

```rust
use std::ops::ControlFlow;

assert!(ControlFlow::<&str, i32>::Break("Stop right there!").is_break());
assert!(!ControlFlow::<&str, i32>::Continue(3).is_break());
```

## `is_continue`

```rust
pub const fn is_continue(&self) -> bool
```

`impl<B, C> ControlFlow<B, C>`. Stable since 1.59.0; const since 1.95.0.

Returns `true` if this is a `Continue` variant.

### Examples

```rust
use std::ops::ControlFlow;

assert!(!ControlFlow::<&str, i32>::Break("Stop right there!").is_continue());
assert!(ControlFlow::<&str, i32>::Continue(3).is_continue());
```

Source: [`control_flow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/control_flow.rs#L156).
