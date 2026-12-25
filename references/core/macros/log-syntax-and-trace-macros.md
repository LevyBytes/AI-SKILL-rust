# `log_syntax!` and `trace_macros!` macros

## `log_syntax!`

```rust
macro_rules! log_syntax {
    ($($arg:tt)*) => { ... };
}
```

`std::log_syntax`, also `core::log_syntax`. Nightly-only: `log_syntax`.

Prints passed tokens into the standard output.

## `trace_macros!`

```rust
macro_rules! trace_macros {
    (true) => { ... };
    (false) => { ... };
}
```

`std::trace_macros`, also `core::trace_macros`. Nightly-only: `trace_macros`.

Enables or disables tracing functionality used for debugging other macros.

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1751).
