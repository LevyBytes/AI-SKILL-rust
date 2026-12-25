# `std::cell::UnsafeCell` struct and its methods

- Open when writing a type whose contents change through `&T` and seeing how shared and exclusive access are handed out. [`std::cell::UnsafeCell` struct, with safe and unsafe usage examples](unsafe-cell-struct.md).
- Open when checking how long `&T` and `&mut T` made from the raw pointer may live and which accesses may overlap. [`UnsafeCell`: aliasing rules](aliasing-rules.md).
- Open when converting between `T` and the cell by pointer cast, or wondering why an `Option` around it grows. [`UnsafeCell`: memory layout](memory-layout.md).
- Open when building a type with interior mutability and putting its value in or taking it back out. [`UnsafeCell`: `new`, `Default`, `From` and `into_inner`](creating-and-into-inner.md).
- Open when unsafe code stores a new value and wants the previous one back. [`UnsafeCell`: `replace`](replace.md).
- Open when existing exclusive data should be viewed as interior-mutable without moving it. [`UnsafeCell`: `from_mut`](from-mut.md).
- Open when unsafe code needs a `*mut T` to the contents, starting from a reference or from a raw pointer to uninitialized memory. [`UnsafeCell`: raw pointers with `get` and `raw_get`](get-and-raw-get.md).
- Open when the wrapper is held exclusively and safe code can reach its contents. [`UnsafeCell`: `get_mut`](get-mut.md).
- Open when unsafe code wants a reference to the contents directly and can promise that no conflicting access exists. [`UnsafeCell`: `as_ref_unchecked` and `as_mut_unchecked`](as-ref-unchecked-and-as-mut-unchecked.md).
- Open when a bound or conversion depends on which traits `UnsafeCell` implements. [Traits implemented by `UnsafeCell`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
