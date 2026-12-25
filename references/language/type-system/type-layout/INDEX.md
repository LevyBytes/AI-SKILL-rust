# Type layout

- Open when starting on how a type is stored in memory, and what `size_of` and `align_of` guarantee. [Type layout: size and alignment](size-and-alignment.md).
- Open when code relies on the size or alignment of an integer, float, `char` or `usize`. [Primitive data layout](primitive-data-layout.md).
- Open when casting between thin and wide pointers, or asking what a `dyn Trait` value itself occupies. [Pointers and references layout, and trait object layout](pointer-reference-and-trait-object-layout.md).
- Open when computing offsets of elements, or viewing strings and slices as bytes. [Array layout, slice layout and `str` layout](array-slice-and-str-layout.md).
- Open when asking whether `(A, B)` or a closure has a guaranteed field order. [Tuple layout and closure layout](tuple-and-closure-layout.md).
- Open when choosing between the default, `C`, primitive and `transparent` forms, or combining them with `align` and `packed`. [Representations: the `repr` attribute](representations.md).
- Open when code without `repr` depends on field order, padding or overlap. [The `Rust` representation](the-rust-representation.md).
- Open when a struct is shared with C, and its field offsets and padding must be computed. [The `C` representation: `#[repr(C)]` Structs](repr-c-structs.md).
- Open when a union is shared with C, and its size and alignment must be computed. [`#[repr(C)]` Unions](repr-c-unions.md).
- Open when a C enum is mirrored in Rust, and an unknown value coming from C would be undefined behavior. [`#[repr(C)]` Field-less Enums](repr-c-field-less-enums.md).
- Open when an enum with data is shared with C as a tagged union. [`#[repr(C)]` Enums With Fields](repr-c-enums-with-fields.md).
- Open when `#[repr(u8)]` or a similar attribute fixes the tag of an enum and its position. [Primitive representations of field-less enums and enums with fields](primitive-representations-of-enums.md).
- Open when `#[repr(C, u8)]` and `#[repr(u8)]` give different layouts. [Combining primitive representations of enums with fields and `#[repr(C)]`](combining-primitive-representations-with-repr-c.md).
- Open when raising the alignment of a struct, or removing padding and then borrowing an unaligned field. [The alignment modifiers `align` and `packed`](the-alignment-modifiers.md).
- Open when a newtype must have the same ABI as the single field it wraps. [The `transparent` representation](the-transparent-representation.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
