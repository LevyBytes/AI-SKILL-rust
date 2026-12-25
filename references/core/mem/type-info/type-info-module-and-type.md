# `std::mem::type_info` module and its `Type` struct

## `std::mem::type_info` module

Module `std::mem::type_info`, also `core::mem::type_info`. Nightly-only: `type_info`.

MVP for exposing compile-time information about types in a
runtime or const-eval processable way.

## `Type` struct

```rust
#[non_exhaustive]
pub struct Type {
    pub kind: TypeKind,
}
```

`std::mem::type_info::Type`, also `core::mem::type_info::Type`. Nightly-only: `type_info`.

Compile-time type information.

### Fields

- **`kind: TypeKind`**: Per-type information

### `of`

```rust
pub const fn of<T: ?Sized>() -> Self
```

`impl Type`. Nightly-only: `type_info`; const is nightly-only: `type_info`.

Returns the type information of the generic type parameter.

Note: Unlike `TypeId`s obtained via `TypeId::of`, the `Type`
struct and its fields contain `TypeId`s that are not necessarily
derived from types that outlive `'static`. This means that using
the `TypeId`s (transitively) obtained from this function will
be able to break invariants that other `TypeId` consuming crates
may have assumed to hold.

### Trait implementations

```rust
impl Debug for Type
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs).
