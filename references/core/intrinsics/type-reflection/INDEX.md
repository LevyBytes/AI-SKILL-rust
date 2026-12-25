# Intrinsics for type identity and reflection

- Open when looking up what `std::any::type_name` and `TypeId::of` compile to, or how reflection finds a trait implementation or generic argument. [Intrinsics about one type: `type_name`, `type_id`, `type_id_eq`, `type_of`, `type_id_vtable` and `type_id_generics`](type-name-type-id-vtable-and-generics.md).
- Open when reflection code asks a `TypeId` for its size, for whether an integer is signed, or for what an array, slice or pointer holds. [`TypeId` intrinsics for simple types: size, sign, array length, element, pointee and function pointer](size-sign-arrays-pointers-and-functions.md).
- Open when reflection counts or names the cases of an enum, or must respect `#[non_exhaustive]`. [`TypeId` intrinsics for enum variants: `type_id_variants`, `variant_name`, `variant_non_exhaustive` and `non_exhaustive`](variants-and-non-exhaustive.md).
- Open when reflection walks the fields of a struct or variant and needs their number, name, type or offset. [`TypeId` intrinsics for fields: `type_id_fields`, `type_id_field_representing_type` and `field_representing_type_name`](fields-and-field-representing-types.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
