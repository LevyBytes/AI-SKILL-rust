# Arrays and Slices

An array is a collection of objects of the same type `T`, stored in contiguous
memory. Arrays are created using brackets `[]`, and their length, which is known
at compile time, is part of their type signature `[T; length]`.

Slices are similar to arrays, but their length is not known at compile time.
Instead, a slice is a two-word object; the first word is a pointer to the data,
the second word is the length of the slice. The word size is the same as usize,
determined by the processor architecture, e.g. 64 bits on an x86-64. Slices can
be used to borrow a section of an array and have the type signature `&[T]`.

The full example is in [arrays-and-slices-example.rs](../../../assets/by-example/arrays-and-slices-example.rs), 57 lines. It is marked `editable,ignore,mdbook-runnable` upstream.

Source: [`array`](https://doc.rust-lang.org/1.100.1/rust-by-example/primitives/array.html).
