# `TypeId`: `non_exhaustive`

```rust
pub const fn non_exhaustive(self) -> bool
```

`impl TypeId`. Nightly-only: `type_info`.

Returns whether a type is marked with `#[non_exhaustive]`.
Returns `false` for everything but adts.

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L568).
