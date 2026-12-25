# `panic_const`: the `*_resumed_panic` functions and `panic_const_gen_fn_none_panic`

## `panic_const_coroutine_resumed_panic`

```rust
pub const fn panic_const_coroutine_resumed_panic() -> !
```

`core::panicking::panic_const::panic_const_coroutine_resumed_panic`. Nightly-only: `panic_internals`.

This is a panic called with a message that's a result of a MIR-produced Assert.

## `panic_const_async_fn_resumed_panic`

```rust
pub const fn panic_const_async_fn_resumed_panic() -> !
```

`core::panicking::panic_const::panic_const_async_fn_resumed_panic`. Nightly-only: `panic_internals`.

This is a panic called with a message that's a result of a MIR-produced Assert.

## `panic_const_async_gen_fn_resumed_panic`

```rust
pub const fn panic_const_async_gen_fn_resumed_panic() -> !
```

`core::panicking::panic_const::panic_const_async_gen_fn_resumed_panic`. Nightly-only: `panic_internals`.

This is a panic called with a message that's a result of a MIR-produced Assert.

## `panic_const_gen_fn_none_panic`

```rust
pub const fn panic_const_gen_fn_none_panic() -> !
```

`core::panicking::panic_const::panic_const_gen_fn_none_panic`. Nightly-only: `panic_internals`.

This is a panic called with a message that's a result of a MIR-produced Assert.

Source: [`panicking.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panicking.rs#L187).
