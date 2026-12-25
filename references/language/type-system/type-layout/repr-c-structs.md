# The `C` representation: `#[repr(C)]` Structs

## The `C` representation

r[layout.repr.c]

r[layout.repr.c.intro]
The `C` representation is designed for dual purposes. One purpose is for creating types that are interoperable with the C Language. The second purpose is to create types that you can soundly perform operations on that rely on data layout such as reinterpreting values as a different type.

Because of this dual purpose, it is possible to create types that are not useful for interfacing with the C programming language.

r[layout.repr.c.constraint]
This representation can be applied to structs, unions, and enums. The exception is [zero-variant enums](../../items/enumerations/zero-variant-enums.md#zero-variant-enums) for which the `C` representation is an error.

## `#[repr(C)]` Structs

r[layout.repr.c.struct]

r[layout.repr.c.struct.align]
The alignment of the struct is the alignment of the most-aligned field in it, or one if there are no fields.

r[layout.repr.c.struct.size-field-offset]
The size and offset of fields is determined by the following algorithm.

Start with a current offset of 0 bytes.

For each field in declaration order in the struct, first determine the size and alignment of the field. If the current offset is not a multiple of the field's alignment, then add padding bytes to the current offset until it is a multiple of the field's alignment. The offset for the field is what the current offset is now. Then increase the current offset by the size of the field.

Finally, the size of the struct is the current offset rounded up to the nearest multiple of the struct's alignment.

Here is the algorithm:

The full example is in [repr-c-structs-example.rs](../../../../assets/language/repr-c-structs-example.rs), 66 lines.

> [!WARNING]
> This mock implementation uses a naive algorithm that ignores overflow issues for the sake of clarity. To perform memory layout computations in actual code, use [`Layout`](../../../core/alloc/layout-struct/layout-struct.md).

> [!NOTE]
> This algorithm can produce [zero-sized](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md) structs. In C, an empty struct declaration like `struct Foo { }` is illegal. However, both gcc and clang support options to enable such structs, and assign them size zero. C++, in contrast, gives empty structs a size of 1, unless they are inherited from or they are fields that have the `[[no_unique_address]]` attribute, in which case they do not increase the overall size of the struct.

Source: [`type-layout`](https://doc.rust-lang.org/1.100.1/reference/type-layout.html#the-c-representation).
