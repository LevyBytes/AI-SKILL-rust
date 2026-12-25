# `std::sync::atomic::spin_loop_hint`: deprecated in favor of `hint::spin_loop`

```rust
pub fn spin_loop_hint()
```

`std::sync::atomic::spin_loop_hint`, also `core::sync::atomic::spin_loop_hint`. Stable since 1.24.0. Deprecated since 1.51.0: use hint::spin_loop instead.

Signals the processor that it is inside a busy-wait spin-loop ("spin lock").

This function is deprecated in favor of [`hint::spin_loop`](../../hint/spin-loop-function.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4944).
