# `TypeId`: `element_ty` and `array_len`

## `element_ty`

```rust
pub const fn element_ty(self) -> Option<TypeId>
```

`impl TypeId`. Nightly-only: `type_info`.

When called on a `TypeId` representing an array or slice this returns the type of each
element otherwise this returns `None`.

### Examples

```rust
#![feature(type_info)]
use std::any::TypeId;

assert_eq!(const { TypeId::of::<[u32; 16]>().element_ty() }, Some(TypeId::of::<u32>()));
assert_eq!(const { TypeId::of::<u8>().element_ty() }, None); // not an array or slice
```

## `array_len`

```rust
pub const fn array_len(self) -> usize
```

`impl TypeId`. Nightly-only: `type_info`.

When called on a `TypeId` representing an array this returns the length of the array in
all other cases this returns zero.

### Examples

```rust
#![feature(type_info)]
use std::any::TypeId;

assert_eq!(const { TypeId::of::<[u32; 16]>().array_len() }, 16);
assert_eq!(const { TypeId::of::<u8>().array_len() }, 0); // not an array
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L293).
