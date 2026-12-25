# `std::boxed::Box` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `Box`, a pointer type that uniquely owns a heap allocation of type `T`. [`std::boxed::Box` struct](box-struct.md).
- Open when a new box is created: from a value, pinned, cloned from a reference, with a default, or in a custom allocator. [`Box`: construction](construction/INDEX.md).
- Open when a box is made from, or turned into, slices, arrays, strings, vectors, errors or reference-counted pointers. [`Box`: conversions](conversions/INDEX.md).
- Open when a box is turned into a raw or `NonNull` pointer and back, or its contents are leaked or accessed by pointer. [`Box`: raw pointers](raw-pointers/INDEX.md).
- Open when heap memory is allocated first and filled later, for one value or a slice. [`Box`: uninitialized and zeroed memory](uninitialized-memory/INDEX.md).
- Open when a boxed `Any` value should become a concrete type if it is one. [`Box`: `downcast` of `dyn Any`, `dyn Any + Send` and `dyn Any + Send + Sync`](downcast.md).
- Open when the concrete type behind a boxed `Any` is already known and the check should be skipped. [`Box`: `downcast_unchecked` of `dyn Any`, `dyn Any + Send` and `dyn Any + Send + Sync`](downcast-unchecked.md).
- Open when a boxed value is needed by value, and the allocation should be freed or kept for the next value. [`Box`: moving the value out with `into_inner` and `take`](into-inner-and-take.md).
- Open when a closure, possibly fallible, turns a boxed value into another boxed value in the same allocation. [`Box`: transforming the value with `map` and `try_map`](map-and-try-map.md).
- Open when the compiler mentions `!Iterator` for a boxed slice or array, or `IntoIterator` impls seem to overlap. [`Box`: why `Box<[T]>` and `Box<[I; N]>` never implement `Iterator`](negative-iterator-impls.md).
- Open when a bound or operator needs `Box` to implement a trait such as `Deref`, `Fn`, `From`, `Hash` or `Unpin`. [Traits implemented by `Box`: operators, conversions, comparison and markers](implemented-operator-and-conversion-traits.md).
- Open when a `Box<dyn Trait>` should itself act as an `Iterator`, `Future`, `Error`, `Read` or `Write`. [Traits implemented by `Box`: formatting, errors, iterators, futures and I/O](implemented-formatting-iterator-and-io-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
