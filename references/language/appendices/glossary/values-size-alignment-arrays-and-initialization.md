# Glossary: values in memory: alignment, size, DST, ZST, array, slice, strings, initialized, uninhabited and undefined behavior

## Alignment

The alignment of a value specifies what addresses values are preferred to start at. Always a power of two. References to a value must be aligned. [More](../../type-system/type-layout/size-and-alignment.md#size-and-alignment).

## Size

The size of a value has two definitions.

The first is that it is how much memory must be allocated to store that value.

The second is that it is the offset in bytes between successive elements in an array with that item type.

It is a multiple of the alignment, including zero. The size can change depending on compiler version (as new optimizations are made) and target platform (similar to how `usize` varies per-platform).

[More](../../type-system/type-layout/size-and-alignment.md#size-and-alignment).

## Dynamically sized type

A dynamically sized type (DST) is a type without a statically known size or alignment.

## Zero-sized type (ZST)

r[glossary.zst]

A type is zero sized (a ZST) if its size is 0. Such types have at most one possible value. Examples include:

- The [unit type](../../type-system/types/tuple-types.md) (see [layout.tuple.unit](../../type-system/type-layout/tuple-and-closure-layout.md)).
- [Function items](../../type-system/types/function-item-types.md) (see [type.fn-item.intro](../../type-system/types/function-item-types.md)).
- The constructors of [tuple-like structs](../../items/structs.md) (see [type.fn-item.intro](../../type-system/types/function-item-types.md)).
- The constructors of [tuple-like enum variants](../../items/enumerations/field-less-enums-and-unit-only-enums.md) (see [type.fn-item.intro](../../type-system/types/function-item-types.md)).
- `repr(Rust)` [structs](../../items/structs.md) with no fields or where all fields are zero sized (see [layout.repr.rust.struct-zst](../../type-system/type-layout/the-rust-representation.md)).
- `repr(C)` [structs](../../items/structs.md) with no fields or where all fields are zero-sized (see [layout.repr.c.struct.size-field-offset](../../type-system/type-layout/repr-c-structs.md)).
- `repr(transparent)` [structs](../../items/structs.md) with no fields or where all fields are zero-sized (see [layout.repr.transparent.layout-abi](../../type-system/type-layout/the-transparent-representation.md)).
- `repr(Rust)` [enums](../../items/enumerations/enum-syntax-and-constructors.md) (without a [primitive representation](../../type-system/type-layout/primitive-representations-of-enums.md) specified) with no variants (see [layout.repr.rust.enum-empty-zst](../../type-system/type-layout/the-rust-representation.md)).
- `repr(Rust)` [enums](../../items/enumerations/enum-syntax-and-constructors.md) (without a [primitive representation](../../type-system/type-layout/primitive-representations-of-enums.md) specified) with a single [field-struct-like variant](../../items/enumerations/enum-syntax-and-constructors.md), a single [unit-struct-like variant](../../items/enumerations/enum-syntax-and-constructors.md), or a single [tuple-struct-like variant](../../items/enumerations/enum-syntax-and-constructors.md) and where the struct-like thing has no fields or where all of the fields are zero sized (see [layout.repr.rust.enum-struct-like-zst](../../type-system/type-layout/the-rust-representation.md)).
- [Arrays](../../type-system/types/array-types.md) of zero-sized types (see [layout.array](../../type-system/type-layout/array-slice-and-str-layout.md)).
- [Arrays](../../type-system/types/array-types.md) of length zero (see [layout.array](../../type-system/type-layout/array-slice-and-str-layout.md)).
- [Unions](../../items/unions/unions.md) of zero-sized types (see [items.union.common-storage](../../items/unions/unions.md)).

The full example is in [values-size-alignment-arrays-and-initialization-example.rs](../../../../assets/language/values-size-alignment-arrays-and-initialization-example.rs), 69 lines.

## Array

An array, sometimes also called a fixed-size array or an inline array, is a value describing a collection of elements, each selected by an index that can be computed at run time by the program. It occupies a contiguous region of memory.

## Slice

A slice is dynamically-sized view into a contiguous sequence, written as `[T]`.

It is often seen in its borrowed forms, either mutable or shared. The shared slice type is `&[T]`, while the mutable slice type is `&mut [T]`, where `T` represents the element type.

## String literal

A string literal is a string stored directly in the final binary, and so will be valid for the `'static` duration.

Its type is `'static` duration borrowed string slice, `&'static str`.

## String slice

A string slice is the most primitive string type in Rust, written as `str`. It is often seen in its borrowed forms, either mutable or shared. The shared string slice type is `&str`, while the mutable string slice type is `&mut str`.

Strings slices are always valid UTF-8.

## Inhabited

A type is inhabited if it has constructors and therefore can be instantiated. An inhabited type is not "empty" in the sense that there can be values of the type. Opposite of [Uninhabited](#uninhabited).

## Initialized

A variable is initialized if it has been assigned a value and hasn't since been moved from. All other memory locations are assumed to be uninitialized. Only unsafe Rust can create a memory location without initializing it.

## Undefined behavior

Compile-time or run-time behavior that is not specified. This may result in, but is not limited to: process termination or corruption; improper, incorrect, or unintended computation; or platform-specific results. [More](../../unsafety/behavior-considered-undefined.md).

## Uninhabited

r[glossary.uninhabited]

A type is uninhabited if it has no constructors and therefore can never be instantiated. An uninhabited type is "empty" in the sense that there are no values of the type. The canonical example of an uninhabited type is the [never type](../../type-system/types/never-type.md) `!`, or an enum with no variants `enum Never { }`. Opposite of [Inhabited](#inhabited).

> [!NOTE]
> Uninhabited types are not necessarily zero sized. For example, `enum Never { }` is uninhabited and zero sized, but `(u8, Never)` is uninhabited and not zero sized.

Source: [`glossary`](https://doc.rust-lang.org/1.100.1/reference/glossary.html#alignment).
