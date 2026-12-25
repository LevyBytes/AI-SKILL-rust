# `panic_const`: the `*_resumed_drop` functions and `panic_const_gen_fn_none_drop`

## `panic_const_coroutine_resumed_drop`

```rust
pub const fn panic_const_coroutine_resumed_drop() -> !
```

`core::panicking::panic_const::panic_const_coroutine_resumed_drop`. Nightly-only: `panic_internals`.

This is a panic called with a message that's a result of a MIR-produced Assert.

## `panic_const_async_fn_resumed_drop`

```rust
pub const fn panic_const_async_fn_resumed_drop() -> !
```

`core::panicking::panic_const::panic_const_async_fn_resumed_drop`. Nightly-only: `panic_internals`.

This is a panic called with a message that's a result of a MIR-produced Assert.

## `panic_const_async_gen_fn_resumed_drop`

```rust
pub const fn panic_const_async_gen_fn_resumed_drop() -> !
```

`core::panicking::panic_const::panic_const_async_gen_fn_resumed_drop`. Nightly-only: `panic_internals`.

This is a panic called with a message that's a result of a MIR-produced Assert.

## `panic_const_gen_fn_none_drop`

```rust
pub const fn panic_const_gen_fn_none_drop() -> !
```

`core::panicking::panic_const::panic_const_gen_fn_none_drop`. Nightly-only: `panic_internals`.

This is a panic called with a message that's a result of a MIR-produced Assert.

Source: [`panicking.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panicking.rs#L209).
