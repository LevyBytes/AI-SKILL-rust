# `ControlFlow`: `map_break` and `map_continue`

## `map_break`

```rust
pub fn map_break<T, F>(self, f: F) -> ControlFlow<T, C>
where
    F: FnOnce(B) -> T,
```

`impl<B, C> ControlFlow<B, C>`. Stable since 1.83.0; const is nightly-only: `const_control_flow`.

Maps `ControlFlow<B, C>` to `ControlFlow<T, C>` by applying a function
to the break value in case it exists.

## `map_continue`

```rust
pub fn map_continue<T, F>(self, f: F) -> ControlFlow<B, T>
where
    F: FnOnce(C) -> T,
```

`impl<B, C> ControlFlow<B, C>`. Stable since 1.83.0; const is nightly-only: `const_control_flow`.

Maps `ControlFlow<B, C>` to `ControlFlow<B, T>` by applying a function
to the continue value in case it exists.

Source: [`control_flow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/control_flow.rs#L280).
