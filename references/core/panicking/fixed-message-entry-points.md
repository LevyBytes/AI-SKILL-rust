# `core::panicking`: `panic`, `panic_nounwind` and `panic_nounwind_nobacktrace`

## `panic`

```rust
pub const fn panic(expr: &'static str) -> !
```

`core::panicking::panic`. Nightly-only: `panic_internals`.

The underlying implementation of core's `panic!` macro when no formatting is used.

## `panic_nounwind`

```rust
pub const fn panic_nounwind(expr: &'static str) -> !
```

`core::panicking::panic_nounwind`. Nightly-only: `panic_internals`.

Like `panic`, but without unwinding and track_caller to reduce the impact on codesize on the caller.
If you want `#[track_caller]` for nicer errors, call `panic_nounwind_fmt` directly.

## `panic_nounwind_nobacktrace`

```rust
pub fn panic_nounwind_nobacktrace(expr: &'static str) -> !
```

`core::panicking::panic_nounwind_nobacktrace`. Nightly-only: `panic_internals`.

Like `panic_nounwind`, but also inhibits showing a backtrace.

Source: [`panicking.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panicking.rs#L138).
