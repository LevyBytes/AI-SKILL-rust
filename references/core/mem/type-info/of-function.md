# `std::mem::type_info::of` function

```rust
#[must_use]
pub const fn of<T: ?Sized>() -> TypeId
```

`std::mem::type_info::of`, also `core::mem::type_info::of`. Nightly-only: `type_info`; const is nightly-only: `type_info`.

Returns the [TypeId](../../any/type-id-struct/type-id-struct.md) of the generic type parameter.

This is identical to [TypeId::of](../../any/type-id-struct/of.md) but without the static lifetime bound. It will be removed
in the future.

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L69).
