# Array layout, slice layout and `str` layout

## Array layout

r[layout.array]

An array of `[T; N]` has a size of `size_of::<T>() * N` and the same alignment of `T`. Arrays are laid out so that the zero-based `nth` element of the array is offset from the start of the array by `n * size_of::<T>()` bytes.

## Slice layout

r[layout.slice]

Slices have the same layout as the section of the array they slice.

> [!NOTE]
> This is about the raw `[T]` type, not pointers (`&[T]`, `Box<[T]>`, etc.) to slices.

## `str` Layout

r[layout.str]

String slices are a UTF-8 representation of characters that have the same layout as slices of type `[u8]`. A reference `&str` has the same layout as a reference `&[u8]`.

Source: [`type-layout`](https://doc.rust-lang.org/1.100.1/reference/type-layout.html#array-layout).
