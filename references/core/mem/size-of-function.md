# `std::mem::size_of` function, with a table of primitive sizes

## `std::mem::size_of` function

```rust
#[must_use]
pub const fn size_of<T>() -> usize
```

`std::mem::size_of`, also `core::mem::size_of`. Stable since 1.0.0; const since 1.24.0.

Returns the size of a type in bytes.

More specifically, this is the offset in bytes between successive elements
in an array with that item type including alignment padding. Thus, for any
type `T` and length `n`, `[T; n]` has a size of `n * size_of::<T>()`.

In general, the size of a type is not stable across compilations, but
specific types such as primitives are.

The following table gives the size for primitives.

Type | `size_of::<Type>()`
---- | ---------------
() | 0
bool | 1
u8 | 1
u16 | 2
u32 | 4
u64 | 8
u128 | 16
i8 | 1
i16 | 2
i32 | 4
i64 | 8
i128 | 16
f32 | 4
f64 | 8
char | 4

Furthermore, `usize` and `isize` have the same size.

The types [`*const T`](../primitive-types/pointer-type/pointer-type.md), `&T`, [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md), [`Option<&T>`](../option/option-enum/option-enum.md), and `Option<Box<T>>` all have
the same size. If `T` is `Sized`, all of those types have the same size as `usize`.

The mutability of a pointer does not change its size. As such, `&T` and `&mut T`
have the same size. Likewise for `*const T` and `*mut T`.

## Examples

```rust
// Some primitives
assert_eq!(4, size_of::<i32>());
assert_eq!(8, size_of::<f64>());
assert_eq!(0, size_of::<()>());

// Some arrays
assert_eq!(8, size_of::<[i32; 2]>());
assert_eq!(12, size_of::<[i32; 3]>());
assert_eq!(0, size_of::<[i32; 0]>());


// Pointer size equality
assert_eq!(size_of::<&i32>(), size_of::<*const i32>());
assert_eq!(size_of::<&i32>(), size_of::<Box<i32>>());
assert_eq!(size_of::<&i32>(), size_of::<Option<&i32>>());
assert_eq!(size_of::<Box<i32>>(), size_of::<Option<Box<i32>>>());
```

Using `#[repr(C)]`.

The full example is in [size-of-function-example.rs](../../../assets/core/size-of-function-example.rs), 41 lines.

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L375).
