# `alloc::slice` module

Module `std::slice`, also `alloc::slice`. Stable since 1.0.0.

Utilities for the slice primitive type.

*[See also the slice primitive type](../../core/primitive-types/slice-type/slice-type.md).*

Most of the structs in this module are iterator types which can only be created
using a certain function. For example, `slice.iter()` yields an [`Iter`](../../core/slice/iter-struct/iter-struct.md).

A few functions are provided to create a slice from a value reference
or from a raw pointer.

Source: [`slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/slice.rs).
