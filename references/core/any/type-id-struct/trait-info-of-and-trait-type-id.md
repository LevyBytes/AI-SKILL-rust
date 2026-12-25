# `TypeId`: `trait_info_of` and `trait_info_of_trait_type_id`

## `trait_info_of`

```rust
pub const fn trait_info_of<'a, T: TryAsDynCompatible<'a> + ?Sized>(
    self,
) -> Option<TraitImpl<T>>
```

`impl TypeId`. Nightly-only: `type_info`.

Checks if the [TypeId](type-id-struct.md) implements the trait. If it does it returns [TraitImpl](../../mem/type-info/trait-impl-struct.md) which can be used to build a fat pointer.
It can only be called at compile time. `self` must be the [TypeId](type-id-struct.md) of a sized type or None will be returned.

### Examples

```rust
#![feature(type_info)]
use std::any::{TypeId};

pub trait Blah {}
impl Blah for u8 {}

assert!(const { TypeId::of::<u8>().trait_info_of::<dyn Blah>() }.is_some());
assert!(const { TypeId::of::<u16>().trait_info_of::<dyn Blah>() }.is_none());
```

## `trait_info_of_trait_type_id`

```rust
pub const fn trait_info_of_trait_type_id(
    self,
    trait_represented_by_type_id: TypeId,
) -> Option<TraitImpl<*const ()>>
```

`impl TypeId`. Nightly-only: `type_info`.

Checks if the [TypeId](type-id-struct.md) implements the trait of `trait_represented_by_type_id`. If it does it returns [TraitImpl](../../mem/type-info/trait-impl-struct.md) which can be used to build a fat pointer.
It can only be called at compile time. `self` must be the [TypeId](type-id-struct.md) of a sized type or None will be returned.

### Examples

```rust
#![feature(type_info)]
use std::any::{TypeId};

pub trait Blah {}
impl Blah for u8 {}

assert!(const { TypeId::of::<u8>().trait_info_of_trait_type_id(TypeId::of::<dyn Blah>()) }.is_some());
assert!(const { TypeId::of::<u16>().trait_info_of_trait_type_id(TypeId::of::<dyn Blah>()) }.is_none());
```

Source: [`any.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/any.rs#L789).
