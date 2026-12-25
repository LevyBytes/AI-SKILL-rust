# Type layout: size and alignment

## Type layout

r[layout]

r[layout.intro]
The layout of a type is its size, alignment, and the relative offsets of its fields. For enums, how the discriminant is laid out and interpreted is also part of type layout.

r[layout.guarantees]
Type layout can be changed with each compilation. Instead of trying to document exactly what is done, we only document what is guaranteed today.

Note that even types with the same layout can still differ in how they are passed across function boundaries. For function call ABI compatibility of types, see [here](../../../core/primitive-types/fn-type/abi-compatibility.md#abi-compatibility).

## Size and alignment

r[layout.properties]

r[layout.properties.intro]
All values have an alignment and size.

r[layout.properties.align]
The *alignment* of a value specifies what addresses are valid to store the value at. A value of alignment `n` must only be stored at an address that is a multiple of n. For example, a value with an alignment of 2 must be stored at an even address, while a value with an alignment of 1 can be stored at any address. Alignment is measured in bytes, and must be at least 1, and always a power of 2. The alignment of a value can be checked with the [`align_of_val`](../../../core/mem/align-of-and-align-of-val.md) function.

r[layout.properties.size]
The *size* of a value is the offset in bytes between successive elements in an array with that item type including alignment padding. The size of a value is always a multiple of its alignment. Note that some types are [zero-sized](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md); 0 is considered a multiple of any alignment (for example, on some platforms, the type `[u16; 0]` has size 0 and alignment 2). The size of a value can be checked with the [`size_of_val`](../../../core/mem/size-of-val-function.md) function.

r[layout.properties.sized]
Types where all values have the same size and alignment, and both are known at compile time, implement the [`Sized`](../../../core/marker/sized-meta-sized-and-pointee-sized-traits.md) trait and can be checked with the [`size_of`](../../../core/mem/size-of-function.md) and [`align_of`](../../../core/mem/align-of-and-align-of-val.md) functions. Types that are not [`Sized`](../../../core/marker/sized-meta-sized-and-pointee-sized-traits.md) are known as [dynamically sized types](../dynamically-sized-types.md). Since all values of a `Sized` type share the same size and alignment, we refer to those shared values as the size of the type and the alignment of the type respectively.

Source: [`type-layout`](https://doc.rust-lang.org/1.100.1/reference/type-layout.html).
