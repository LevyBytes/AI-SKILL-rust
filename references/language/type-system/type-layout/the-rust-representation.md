# The `Rust` representation

r[layout.repr.rust]

r[layout.repr.rust.intro]
The `Rust` representation is the default representation for nominal types without a `repr` attribute. Using this representation explicitly through a `repr` attribute is guaranteed to be the same as omitting the attribute entirely.

r[layout.repr.rust.layout]
The only data layout guarantees made by this representation are those required for soundness. These are:

 1. The offset of a field is divisible by that field's alignment.
 2. The alignment of the type is at least the maximum alignment of its fields.

r[layout.repr.rust.struct]
For [structs](../../items/structs.md), it is further guaranteed that the fields do not overlap. That is, the fields can be ordered such that the offset plus the size of any field is less than or equal to the offset of the next field in the ordering. The ordering does not have to be the same as the order in which the fields are specified in the declaration of the type.

Be aware that this guarantee does not imply that the fields have distinct addresses: [zero-sized types](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md) may have the same address as other fields in the same struct.

r[layout.repr.rust.struct-zst]
For [structs](../../items/structs.md) with no fields or where all fields are [zero sized](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md), it is further guaranteed that the structs are themselves [zero sized](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md).

r[layout.repr.rust.enum-empty-zst]
[Enums](../../items/enumerations/enum-syntax-and-constructors.md) (without a [primitive representation](primitive-representations-of-enums.md) specified) with no variants are [zero sized](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md).

> [!NOTE]
> Such enums are [uninhabited](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md).

r[layout.repr.rust.enum-struct-like-zst]
For [enums](../../items/enumerations/enum-syntax-and-constructors.md) (without a [primitive representation](primitive-representations-of-enums.md) specified) with a single field-struct-like variant, a single unit-struct-like variant, or a single tuple-struct-like variant and where the struct-like thing has no fields or where all of the fields are [zero sized](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md), the enums themselves are [zero sized](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md).

```rust
# use core::mem::size_of;
enum E1 {
    V {},
}

enum E2 {
    V { f: () },
}

enum E3 {
    V,
}

enum E4 {
    V(),
}

enum E5 {
    V(()),
}

assert_eq!(size_of::<E1>(), 0);
assert_eq!(size_of::<E2>(), 0);
assert_eq!(size_of::<E3>(), 0);
assert_eq!(size_of::<E4>(), 0);
assert_eq!(size_of::<E5>(), 0);
```

r[layout.repr.rust.unspecified]
There are no other guarantees of data layout made by this representation.

Source: [`type-layout`](https://doc.rust-lang.org/1.100.1/reference/type-layout.html#the-rust-representation).
