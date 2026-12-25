# `Simd`: layout, alignment and access through raw pointers

## Layout

`Simd<T, N>` has a layout similar to `[T; N]` (identical "shapes"), with a greater alignment.
`[T; N]` is aligned to `T`, but `Simd<T, N>` will have an alignment based on both `T` and `N`.
Thus it is sound to [`transmute`](../../intrinsics/transmute/transmute-function.md) `Simd<T, N>` to `[T; N]` and should optimize to "zero cost",
but the reverse transmutation may require a copy the compiler cannot simply elide.

`N` cannot be 0 and may be at most 64. This limit may be increased in the future.

## Safe SIMD with Unsafe Rust

Operations with `Simd` are typically safe, but there are many reasons to want to combine SIMD with `unsafe` code.
Care must be taken to respect differences between `Simd` and other types it may be transformed into or derived from.
In particular, the layout of `Simd<T, N>` may be similar to `[T; N]`, and may allow some transmutations,
but references to `[T; N]` are not interchangeable with those to `Simd<T, N>`.
Thus, when using `unsafe` Rust to read and write `Simd<T, N>` through [raw pointers](../../primitive-types/pointer-type/pointer-type.md), it is a good idea to first try with
[`read_unaligned`](../../primitive-types/pointer-type/reading-and-writing/read-and-read-unaligned.md) and [`write_unaligned`](../../primitive-types/pointer-type/reading-and-writing/write-and-write-unaligned.md#write_unaligned). This is because:

- [`read`](../../primitive-types/pointer-type/reading-and-writing/read-and-read-unaligned.md) and [`write`](../../primitive-types/pointer-type/reading-and-writing/write-and-write-unaligned.md#write) require full alignment (in this case, `Simd<T, N>`'s alignment)
- `Simd<T, N>` is often read from or written to [`[T]`](../../primitive-types/slice-type/slice-type.md) and other types aligned to `T`
- combining these actions violates the `unsafe` contract and explodes the program into
  a puff of **undefined behavior**
- the compiler can implicitly adjust layouts to make unaligned reads or writes fully aligned
  if it sees the optimization
- most contemporary processors with "aligned" and "unaligned" read and write instructions
  exhibit no performance difference if the "unaligned" variant is aligned at runtime

Less obligations mean unaligned reads and writes are less likely to make the program unsound,
and may be just as fast as stricter alternatives.
When trying to guarantee alignment, [`[T]::as_simd`](../../primitive-types/slice-type/views-and-pointers/as-simd-and-as-simd-mut.md#as_simd) is an option for
converting `[T]` to `[Simd<T, N>]`, and allows soundly operating on an aligned SIMD body,
but it may cost more time when handling the scalar head and tail.
If these are not enough, it is most ideal to design data structures to be already aligned
to `align_of::<Simd<T, N>>()` before using `unsafe` Rust to read or write.
Other ways to compensate for these facts, like materializing `Simd` to or from an array first,
are handled by safe methods like [`Simd::from_array`](converting-to-and-from-arrays.md#from_array) and [`Simd::from_slice`](from-slice-and-copy-to-slice.md#from_slice).

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L108).
