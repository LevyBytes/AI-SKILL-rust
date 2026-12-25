# `TypeId`: `info`

```rust
pub const fn info(self) -> Type
```

`impl TypeId`. Nightly-only: `type_info`.

Compute the type information of a concrete type.
It can only be called at compile time.

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L40).
