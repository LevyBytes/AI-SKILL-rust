# `std::boxed` module: `Box` and `ThinBox`

- Open when a value should move to the heap, or a recursive type needs a known size. [`std::boxed` module](boxed-module.md).
- Open when working with `Box`, a pointer type that uniquely owns a heap allocation of type `T`. [`std::boxed::Box` struct, with its methods and its trait implementations](box-struct/INDEX.md).
- Open when working with `ThinBox`, a thin pointer for heap allocation, regardless of T. [`std::boxed::ThinBox` struct, with its methods and its trait implementations](thin-box-struct/INDEX.md).
- Open when a `Box` crosses an FFI boundary, or a box is built from memory that an allocator or C code handed out. [`std::boxed`: memory layout of `Box` and exchange with raw pointers and C](memory-layout-and-c-compatibility.md).
- Open when a raw pointer derived from a box is used after the box was moved, mutated or borrowed. [`std::boxed`: aliasing rules for unsafe code with `Box`](aliasing-rules-for-unsafe-code.md).
- Open when calling `into_iter()` on a `Box<[T]>` yields references in one edition and values in another. [`std::boxed`: `into_iter` on boxed slices before and after the 2024 edition](boxed-slice-into-iter-by-edition.md).
- Open when working with `BoxedArrayIntoIter`, a by-value `Box<[T; N]>` iterator. [`std::boxed::BoxedArrayIntoIter` struct](boxed-array-into-iter-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
