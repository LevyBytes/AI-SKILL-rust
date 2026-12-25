# `panic_const`: `panic_const_div_by_zero` and `panic_const_rem_by_zero`

## `panic_const_div_by_zero`

```rust
pub const fn panic_const_div_by_zero() -> !
```

`core::panicking::panic_const::panic_const_div_by_zero`. Nightly-only: `panic_internals`.

This is a panic called with a message that's a result of a MIR-produced Assert.

## `panic_const_rem_by_zero`

```rust
pub const fn panic_const_rem_by_zero() -> !
```

`core::panicking::panic_const::panic_const_rem_by_zero`. Nightly-only: `panic_internals`.

This is a panic called with a message that's a result of a MIR-produced Assert.

Source: [`panicking.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panicking.rs#L187).
