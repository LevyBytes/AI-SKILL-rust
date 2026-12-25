# `TypeId`: `generics`

```rust
pub const fn generics(self) -> &'static [Generic]
```

`impl TypeId`. Nightly-only: `type_info`.

Returns a list of generic parameters of the type.
Returns an empty slice for everything that doesn't have generics.

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L577).
