# Intrinsics that report type layout

- Open when a container may skip the loop that runs destructors for plain data. [`std::intrinsics::needs_drop`: whether a type has drop glue](needs-drop-function.md).
- Open when the number that identifies the active variant is read, as in `mem::discriminant`. [`std::intrinsics::discriminant_value`: the tag of an enum value](discriminant-value-function.md).
- Open when a `dyn Trait` pointer's vtable must tell how large the concrete type is and how it is aligned. [Vtable intrinsics: `vtable_size` and `vtable_align`](vtable-size-and-vtable-align.md).
- Open when the bytes taken by a type, or by a possibly unsized value behind a pointer, are needed. [Size intrinsics: `size_of` and `size_of_val`](size-of-and-size-of-val.md).
- Open when the address multiple required by a type, or by a possibly unsized value behind a pointer, is needed. [Alignment intrinsics: `align_of` and `align_of_val`](align-of-and-align-of-val.md).
- Open when the byte position of a struct field is needed, the intrinsics behind the `offset_of!` macro and field types. [Field offset intrinsics: `offset_of` and `field_offset`](offset-of-and-field-offset.md).
- Open when an array should have one slot for each case of an enum. [`std::intrinsics::variant_count`: the number of enum variants](variant-count-function.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
