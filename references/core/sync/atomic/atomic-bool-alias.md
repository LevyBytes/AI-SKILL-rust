# `AtomicBool`: the atomic flag

```rust
pub type AtomicBool = Atomic<bool>;
```

`std::sync::atomic::AtomicBool`, also `core::sync::atomic::AtomicBool`. Stable since 1.0.0.

A boolean type which can be safely shared between threads.

This type has the same size, alignment, and bit validity as a [`bool`](../../primitive-types/bool-type/bool-type.md).

**Note**: This type is only available on platforms that support atomic
loads and stores of `u8`.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L416).
