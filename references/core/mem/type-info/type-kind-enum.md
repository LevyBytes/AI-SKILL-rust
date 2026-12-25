# `std::mem::type_info::TypeKind` enum

```rust
#[non_exhaustive]
pub enum TypeKind {
    Tuple,
    Array,
    Slice,
    DynTrait(DynTrait),
    Struct,
    Enum,
    Union,
    Bool,
    Char,
    Int,
    Float,
    Str(Str),
    Reference,
    Pointer,
    FnPtr,
    Other,
}
```

`std::mem::type_info::TypeKind`, also `core::mem::type_info::TypeKind`. Nightly-only: `type_info`.

Compile-time type information.

## Variants

**`Tuple`**: Tuples.

**`Array`**: Arrays.

**`Slice`**: Slices.

**`DynTrait`**: Dynamic Traits.

**`Struct`**: Structs.

**`Enum`**: Enums.

**`Union`**: Unions.

**`Bool`**: Primitive boolean type.

**`Char`**: Primitive character type.

**`Int`**: Primitive signed and unsigned integer type.

**`Float`**: Primitive floating-point type.

**`Str`**: String slice type.

**`Reference`**: References.

**`Pointer`**: Pointers.

**`FnPtr`**: Function pointers.

**`Other`**: FIXME(#146922): add all the common types
non exhaustive list:

- Never

## Trait implementations

```rust
impl Debug for TypeKind
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L77).
