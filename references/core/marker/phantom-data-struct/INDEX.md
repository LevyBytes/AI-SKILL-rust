# `std::marker::PhantomData` struct

- Open when the compiler rejects an unused parameter, or the size and alignment of the marker matter. [`std::marker::PhantomData` struct: purpose and layout](phantom-data-struct-and-layout.md).
- Open when a struct holds raw pointers and must carry the lifetime of the data they refer to. [`PhantomData`: unused lifetime parameters](unused-lifetime-parameters.md).
- Open when a foreign handle is typed by a parameter that the struct does not store. [`PhantomData`: unused type parameters](unused-type-parameters.md).
- Open when it is unclear whether `PhantomData<T>` makes a struct count as an owner of `T`. [`PhantomData`: ownership and the drop check](ownership-and-the-drop-check.md).
- Open when a bound or conversion depends on which traits `PhantomData` implements. [Traits implemented by `PhantomData`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
