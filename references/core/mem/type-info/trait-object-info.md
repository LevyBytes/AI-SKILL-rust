# `std::mem::type_info`: `DynTrait`, `DynTraitPredicate` and `Trait`

## `DynTrait` struct

```rust
#[non_exhaustive]
pub struct DynTrait {
    pub predicates: &'static [DynTraitPredicate],
}
```

`std::mem::type_info::DynTrait`, also `core::mem::type_info::DynTrait`. Nightly-only: `type_info`.

Compile-time type information about dynamic traits.
FIXME(#146922): Add super traits and generics

### Fields

- **`predicates: &'static [DynTraitPredicate]`**: The predicates of  a dynamic trait.

### Trait implementations

```rust
impl Debug for DynTrait
```

## `DynTraitPredicate` struct

```rust
#[non_exhaustive]
pub struct DynTraitPredicate {
    pub trait_ty: Trait,
}
```

`std::mem::type_info::DynTraitPredicate`, also `core::mem::type_info::DynTraitPredicate`. Nightly-only: `type_info`.

Compile-time type information about a dynamic trait predicate.

### Fields

- **`trait_ty: Trait`**: The type of the trait as a dynamic trait type.

### Trait implementations

```rust
impl Debug for DynTraitPredicate
```

## `Trait` struct

```rust
#[non_exhaustive]
pub struct Trait {
    pub ty: TypeId,
    pub is_auto: bool,
}
```

`std::mem::type_info::Trait`, also `core::mem::type_info::Trait`. Nightly-only: `type_info`.

Compile-time type information about a trait.

### Fields

- **`ty: TypeId`**: The TypeId of the trait as a dynamic type
- **`is_auto: bool`**: Whether the trait is an auto trait

### Trait implementations

```rust
impl Debug for Trait
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L119).
