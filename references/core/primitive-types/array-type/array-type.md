# Primitive type `array`: creation, implemented traits and coercion to slices

Primitive type `array`.

Stable since 1.0.0.

A fixed-size array, denoted `[T; N]`, for the element type, `T`, and the
non-negative compile-time constant size, `N`.

There are two syntactic forms for creating an array:

* A list with each element, i.e., `[x, y, z]`.
* A repeat expression `[expr; N]` where `N` is how many times to repeat `expr` in the array. `expr` must either be:

  * A value of a type implementing the [`Copy`](../../marker/copy-trait/copy-trait.md) trait
  * A `const` value

Note that `[expr; 0]` is allowed, and produces an empty array.
This will still evaluate `expr`, however, and immediately drop the resulting value, so
be mindful of side effects.

Arrays of *any* size implement the following traits if the element type allows it:

- [`Copy`](../../marker/copy-trait/copy-trait.md)
- [`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md)
- [`Debug`](../../fmt/debug-trait/debug-trait.md)
- [`IntoIterator`](../../iter/into-iterator-trait.md) (implemented for `[T; N]`, `&[T; N]` and `&mut [T; N]`)
- [`PartialEq`](../../cmp/partial-eq-trait/partial-eq-trait.md), [`PartialOrd`](../../cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md), [`Eq`](../../cmp/eq-trait-and-derive.md), [`Ord`](../../cmp/ord-trait/ord-trait-and-corollaries.md)
- [`Hash`](../../hash/hash-trait/hash-trait.md)
- [`AsRef`](../../convert/as-ref-trait/as-ref-trait-and-method.md), [`AsMut`](../../convert/as-mut-trait.md)
- [`Borrow`](../../borrow-trait/borrow-trait-and-method.md#borrow), [`BorrowMut`](../../borrow-module.md)

Arrays of sizes from 0 to 32 (inclusive) implement the [`Default`](../../default-trait/default-trait.md) trait
if the element type allows it. As a stopgap, trait implementations are
statically generated up to size 32.

Arrays of sizes from 1 to 12 (inclusive) implement [`From<Tuple>`](../../convert/from-trait/from-trait-and-method.md#from), where `Tuple`
is a homogeneous [tuple](../tuple-type/tuple-type.md) of appropriate length.

Arrays coerce to [slices (`[T]`)](../slice-type/slice-type.md), so a slice method may be called on
an array. Indeed, this provides most of the API for working with arrays.

Slices have a dynamic size and do not coerce to arrays. Instead, use
`slice.try_into().unwrap()` or `<ArrayType>::try_from(slice).unwrap()`.

Array's `try_from(slice)` implementations (and the corresponding `slice.try_into()`
array implementations) succeed if the input slice length is the same as the result
array length. They optimize especially well when the optimizer can easily determine
the slice length, e.g. `<[u8; 4]>::try_from(&slice[4..8]).unwrap()`. Array implements
[TryFrom](../../convert/try-from-trait.md) returning:

- `[T; N]` copies from the slice's elements
- `&[T; N]` references the original slice's elements
- `&mut [T; N]` references the original slice's elements

You can move elements out of an array with a [slice pattern](../../../language/patterns/slice-patterns.md#slice-patterns). If you want
one element, see [`mem::replace`](../../mem/replace-function.md).

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L802).
