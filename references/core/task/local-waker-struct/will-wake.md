# `LocalWaker`: `will_wake`

```rust
#[must_use]
pub fn will_wake(&self, other: &LocalWaker) -> bool
```

`impl LocalWaker`. Nightly-only: `local_waker`.

Returns `true` if this `LocalWaker` and another `LocalWaker` would awake the same task.

This function works on a best-effort basis, and may return false even
when the `Waker`s would awaken the same task. However, if this function
returns `true`, it is guaranteed that the `Waker`s will awaken the same task.

This function is primarily used for optimization purposes - for example,
this type's [`clone_from`](local-waker-struct.md) implementation uses it to
avoid cloning the waker when they would wake the same task anyway.

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L808).
