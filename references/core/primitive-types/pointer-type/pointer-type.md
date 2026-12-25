# Primitive type `pointer`: validity, storing and null

Primitive type `pointer`.

Stable since 1.0.0.

Raw, unsafe pointers, `*const T`, and `*mut T`.

*[See also the `std::ptr` module](../../ptr/ptr-module-validity-and-alignment.md).*

Working with raw pointers in Rust is uncommon, typically limited to a few patterns. Raw pointers
can be out-of-bounds, unaligned, or [`null`](../../ptr/null-and-null-mut.md#null). However, when loading from or storing to a raw
pointer, it must be [valid](../../ptr/ptr-module-validity-and-alignment.md#safety) for the given access and aligned. When using a field expression,
tuple index expression, or array/slice index expression on a raw pointer, it follows the rules
of [in-bounds pointer arithmetic](arithmetic/offset-and-byte-offset-on-const-pointers.md#offset).

Storing through a raw pointer using `*ptr = data` calls `drop` on the old value, so
[`write`](../../ptr/write-function.md) must be used if the type has drop glue and memory is not already
initialized - otherwise `drop` would be called on the uninitialized memory.

Use the [`null`](../../ptr/null-and-null-mut.md#null) and [`null_mut`](../../ptr/null-and-null-mut.md#null_mut) functions to create null pointers, and the
[`is_null`](null-and-references/is-null.md) method of the `*const T` and `*mut T` types to check for null.
The `*const T` and `*mut T` types also define the [`offset`](arithmetic/offset-and-byte-offset-on-const-pointers.md#offset) method, for
pointer math.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L590).
