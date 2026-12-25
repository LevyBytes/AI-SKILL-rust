# `std::mem::type_info`: `Generic`, `Lifetime`, `GenericType` and `Const`

## `Generic` enum

```rust
#[non_exhaustive]
pub enum Generic {
    Lifetime(Lifetime),
    Type(GenericType),
    Const(Const),
}
```

`std::mem::type_info::Generic`, also `core::mem::type_info::Generic`. Nightly-only: `type_info`.

Compile-time type information about instantiated generics of structs, enum and union variants.

### Variants

- **`Lifetime`**: Lifetimes.
- **`Type`**: Types.
- **`Const`**: Const parameters.

### Trait implementations

```rust
impl Debug for Generic
```

## `Lifetime` struct

```rust
#[non_exhaustive]
pub struct Lifetime {}
```

`std::mem::type_info::Lifetime`, also `core::mem::type_info::Lifetime`. Nightly-only: `type_info`.

Compile-time type information about generic lifetimes.

### Trait implementations

```rust
impl Debug for Lifetime
```

## `GenericType` struct

```rust
#[non_exhaustive]
pub struct GenericType {
    pub ty: TypeId,
}
```

`std::mem::type_info::GenericType`, also `core::mem::type_info::GenericType`. Nightly-only: `type_info`.

Compile-time type information about instantiated generic types.

### Fields

- **`ty: TypeId`**: The type itself.

### Trait implementations

```rust
impl Debug for GenericType
```

## `Const` struct

```rust
#[non_exhaustive]
pub struct Const {
    pub ty: TypeId,
}
```

`std::mem::type_info::Const`, also `core::mem::type_info::Const`. Nightly-only: `type_info`.

Compile-time type information about generic const parameters.

### Fields

- **`ty: TypeId`**: The const's type.

### Trait implementations

```rust
impl Debug for Const
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L149).
