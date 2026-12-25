# `ControlFlow`: `break_value`, `continue_value`, `break_ok` and `continue_ok`

## `break_value`

```rust
pub fn break_value(self) -> Option<B>
```

`impl<B, C> ControlFlow<B, C>`. Stable since 1.83.0; const is nightly-only: `const_control_flow`.

Converts the `ControlFlow` into an `Option` which is `Some` if the
`ControlFlow` was `Break` and `None` otherwise.

### Examples

```rust
use std::ops::ControlFlow;

assert_eq!(ControlFlow::<&str, i32>::Break("Stop right there!").break_value(), Some("Stop right there!"));
assert_eq!(ControlFlow::<&str, i32>::Continue(3).break_value(), None);
```

## `continue_value`

```rust
pub fn continue_value(self) -> Option<C>
```

`impl<B, C> ControlFlow<B, C>`. Stable since 1.83.0; const is nightly-only: `const_control_flow`.

Converts the `ControlFlow` into an `Option` which is `Some` if the
`ControlFlow` was `Continue` and `None` otherwise.

### Examples

```rust
use std::ops::ControlFlow;

assert_eq!(ControlFlow::<&str, i32>::Break("Stop right there!").continue_value(), None);
assert_eq!(ControlFlow::<&str, i32>::Continue(3).continue_value(), Some(3));
```

## `break_ok`

```rust
pub const fn break_ok(self) -> Result<B, C>
```

`impl<B, C> ControlFlow<B, C>`. Stable since 1.96.0; const since 1.96.0.

Converts the `ControlFlow` into a `Result` which is `Ok` if the
`ControlFlow` was `Break` and `Err` if otherwise.

### Examples

The full example is in [converting-to-option-and-result-example.rs](../../../../../assets/core/converting-to-option-and-result-example.rs), 56 lines.

## `continue_ok`

```rust
pub const fn continue_ok(self) -> Result<C, B>
```

`impl<B, C> ControlFlow<B, C>`. Stable since 1.96.0; const since 1.96.0.

Converts the `ControlFlow` into a `Result` which is `Ok` if the
`ControlFlow` was `Continue` and `Err` if otherwise.

### Examples

The full example is in [converting-to-option-and-result-example-two.rs](../../../../../assets/core/converting-to-option-and-result-example-two.rs), 55 lines.

Source: [`control_flow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/control_flow.rs#L191).
