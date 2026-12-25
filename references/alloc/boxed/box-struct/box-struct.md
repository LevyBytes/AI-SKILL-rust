# `std::boxed::Box` struct

`std::boxed::Box`, also `alloc::boxed::Box`.

```rust
pub struct Box<T: ?Sized, A: Allocator = Global>(/* private fields */);
```

Stable since 1.0.0.

A pointer type that uniquely owns a heap allocation of type `T`.

See the [module-level documentation](../boxed-module.md) for more.

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L243).
