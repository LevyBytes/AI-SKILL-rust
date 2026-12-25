# Primitive representations of field-less enums and enums with fields

r[layout.repr.primitive]

r[layout.repr.primitive.intro]
The *primitive representations* are the representations with the same names as the primitive integer types. That is: `u8`, `u16`, `u32`, `u64`, `u128`, `usize`, `i8`, `i16`, `i32`, `i64`, `i128`, and `isize`.

r[layout.repr.primitive.constraint]
Primitive representations can only be applied to enumerations and have different behavior whether the enum has fields or no fields. It is an error for [zero-variant enums](../../items/enumerations/zero-variant-enums.md#zero-variant-enums) to have a primitive representation. Combining two primitive representations together is an error.

## Primitive representation of field-less enums

r[layout.repr.primitive.enum]

A [field-less enum](../../items/enumerations/field-less-enums-and-unit-only-enums.md) with a primitive representation has the same size and alignment as the primitive type of the same name.

> [!NOTE]
> Enums with a primitive representation have discriminant values of the type named by the representation. See [items.enum.discriminant.type-primitive](../../items/enumerations/explicit-and-implicit-discriminants.md).

## Primitive representation of enums with fields

r[layout.repr.primitive.adt]

The representation of a primitive representation enum is a `repr(C)` union of `repr(C)` structs for each variant with a field. The first field of each struct in the union is the primitive representation version of the enum with all fields removed ("the tag") and the remaining fields are the fields of that variant.

> [!NOTE]
> This representation is unchanged if the tag is given its own member in the union, should that make manipulation more clear for you (although to follow the C++ standard the tag member should be wrapped in a `struct`).

> [!NOTE]
> This representation is quite different from `repr(C)` for enums with fields.

```rust
// This enum has the same representation as ...
#[repr(u8)]
enum MyEnum {
    A(u32),
    B(f32, u64),
    C { x: u32, y: u8 },
    D,
 }

// ... this union.
#[repr(C)]
union MyEnumRepr {
    A: MyVariantA,
    B: MyVariantB,
    C: MyVariantC,
    D: MyVariantD,
}

// This is the discriminant enum.
#[repr(u8)]
#[derive(Copy, Clone)]
enum MyEnumDiscriminant { A, B, C, D }

#[repr(C)]
#[derive(Clone, Copy)]
struct MyVariantA(MyEnumDiscriminant, u32);

#[repr(C)]
#[derive(Clone, Copy)]
struct MyVariantB(MyEnumDiscriminant, f32, u64);

#[repr(C)]
#[derive(Clone, Copy)]
struct MyVariantC { tag: MyEnumDiscriminant, x: u32, y: u8 }

#[repr(C)]
#[derive(Clone, Copy)]
struct MyVariantD(MyEnumDiscriminant);
```

Source: [`type-layout`](https://doc.rust-lang.org/1.100.1/reference/type-layout.html#primitive-representations).
