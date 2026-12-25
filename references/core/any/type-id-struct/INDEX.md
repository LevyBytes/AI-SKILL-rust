# `std::any::TypeId` struct, with its methods

- Open when an identifier for a type is stored or compared, and its ordering between releases or the `'static` limit matters. [`std::any::TypeId` struct](type-id-struct.md).
- Open when the identifier of a named type is needed, for example as a map key. [`TypeId`: `of`](of.md).
- Open when compile-time reflection should describe what kind of type this is. [`TypeId`: `info`](info.md).
- Open when compile-time reflection must tell `i32` from `u32`. [`TypeId`: `is_signed`](is-signed.md).
- Open when compile-time reflection over an array or slice needs its item type or length. [`TypeId`: `element_ty` and `array_len`](element-ty-and-array-len.md).
- Open when compile-time reflection needs the bytes a type takes, or `None` for unsized ones. [`TypeId`: `size`](size.md).
- Open when compile-time reflection counts the cases of an enum or picks one by index. [`TypeId`: `variants` and `variant`](variants-and-variant.md).
- Open when compile-time reflection needs the number of fields of a struct or enum case. [`TypeId`: `fields`](fields.md).
- Open when compile-time reflection picks one field by index and asks for its type or offset. [`TypeId`: `field`](field.md).
- Open when compile-time reflection must respect a type that may grow new fields or variants. [`TypeId`: `non_exhaustive`](non-exhaustive.md).
- Open when compile-time reflection lists the arguments that a generic type was given. [`TypeId`: `generics`](generics.md).
- Open when compile-time reflection over a reference or raw pointer needs the pointee or its mutability. [`TypeId`: `points_to` and `points_mutably`](points-to-and-points-mutably.md).
- Open when compile-time reflection needs the arguments, return type or ABI of a `fn` type. [`TypeId`: `function_ptr`](function-ptr.md).
- Open when compile-time code asks whether a type implements a trait and wants its vtable. [`TypeId`: `trait_info_of` and `trait_info_of_trait_type_id`](trait-info-of-and-trait-type-id.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
