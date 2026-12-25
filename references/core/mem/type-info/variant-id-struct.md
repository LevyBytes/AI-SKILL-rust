# `std::mem::type_info::VariantId` struct

```rust
pub struct VariantId { /* private fields */ }
```

`std::mem::type_info::VariantId`, also `core::mem::type_info::VariantId`. Nightly-only: `type_info`.

Variant representing type ID. Representing a variant of an enum.

## `name`

```rust
pub const fn name(self) -> &'static str
```

`impl VariantId`. Nightly-only: `type_info`.

Returns the name of the variant.

```rust
#![feature(type_info)]
use std::any::TypeId;

enum Enum {
    Unit,
    Tuple(bool),
    Struct { a: bool },
}
assert_eq!(
    const { TypeId::of::<Enum>().variant(1).name() },
    "Tuple",
);
```

## `non_exhaustive`

```rust
pub const fn non_exhaustive(self) -> bool
```

`impl VariantId`. Nightly-only: `type_info`.

Returns whether this variant is marked with `#[non_exhaustive]`.

## Trait implementations

```rust
impl Clone for VariantId
impl StructuralPartialEq for VariantId
impl PartialEq for VariantId
impl Eq for VariantId
impl Copy for VariantId
impl PartialOrd for VariantId
impl Ord for VariantId
impl Hash for VariantId
impl Debug for VariantId
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L666).
