# Pointed-to bytes, places based on misaligned pointers and dangling pointers

## Pointed-to bytes

r[undefined.pointed-to]

The span of bytes a pointer or reference "points to" is determined by the pointer value and the size of the pointee type (using `size_of_val`).

## Places based on misaligned pointers

r[undefined.misaligned]

r[undefined.misaligned.ptr]
A place is said to be "based on a misaligned pointer" if the last `*` projection during place computation was performed on a pointer that was not aligned for its type. (If there is no `*` projection in the place expression, then this is accessing the field of a local or `static` and rustc will guarantee proper alignment. If there are multiple `*` projections, then each of them incurs a load of the pointer-to-be-dereferenced itself from memory, and each of these loads is subject to the alignment constraint. Note that some `*` projections can be omitted in surface Rust syntax due to automatic dereferencing; we are considering the fully expanded place expression here.)

For instance, if `ptr` has type `*const S` where `S` has an alignment of 8, then `ptr` must be 8-aligned or else `(*ptr).f` is "based on an misaligned pointer". This is true even if the type of the field `f` is `u8` (i.e., a type with alignment 1). In other words, the alignment requirement derives from the type of the pointer that was dereferenced, *not* the type of the field that is being accessed.

r[undefined.misaligned.load-store]
Note that a place based on a misaligned pointer only leads to undefined behavior when it is loaded from or stored to.

r[undefined.misaligned.raw]
`&raw const`/`&raw mut` on such a place is allowed.

r[undefined.misaligned.reference]
`&`/`&mut` on a place requires the alignment of the field type (or else the program would be "producing an invalid value"), which generally is a less restrictive requirement than being based on an aligned pointer.

r[undefined.misaligned.packed]
Taking a reference will lead to a compiler error in cases where the field type might be more aligned than the type that contains it, i.e., `repr(packed)`. This means that being based on an aligned pointer is always sufficient to ensure that the new reference is aligned, but it is not always necessary.

## Dangling pointers

r[undefined.dangling]

r[undefined.dangling.def]
A reference/pointer is "dangling" if not all of the bytes it [points to](#pointed-to-bytes) are part of the same live allocation (so in particular they all have to be part of *some* allocation).

> [!NOTE]
> This implies that the dynamic size of a Rust value (as determined by `size_of_val`) must never exceed `isize::MAX`, since it is impossible for a single allocation to be larger than `isize::MAX`.

> [!NOTE]
> This also implies that if the [size is 0](../appendices/glossary/values-size-alignment-arrays-and-initialization.md), then the pointer is trivially never "dangling" (even if it is a null pointer).

Source: [`behavior-considered-undefined`](https://doc.rust-lang.org/1.100.1/reference/behavior-considered-undefined.html#pointed-to-bytes).
