# Data Representation in Rust

- Open when asking why layout matters to unsafe code before looking up one kind of type. [Data Representation in Rust](data-representation-in-rust.md).
- Open when computing where padding goes in a struct or how large it is. [`repr(Rust)`: Size, alignment and padding of types](size-alignment-and-padding-of-types.md).
- Open when asking whether two generic structs have equal layout, or why `Option<&T>` is no larger than a pointer. [Field reordering and enum layout](field-reordering-and-enum-layout.md).
- Open when working with `str`, slices, trait objects or a struct whose last field is unsized. [Exotically Sized Types: Dynamically Sized Types (DSTs)](dynamically-sized-types-dsts.md).
- Open when a type has no fields, and allocation or pointer offsets with size 0 need care. [Zero Sized Types (ZSTs)](zero-sized-types-zsts.md).
- Open when an enum without variants marks a case as impossible, or stands in wrongly for C's `void*`. [Empty Types such as `Void`](empty-types.md).
- Open when an opaque C type of unknown size should be modeled. [Extern Types](extern-types.md).
- Open when a struct crosses FFI or needs a predictable field order. [Alternative representations: `repr(C)`](repr-c.md).
- Open when a wrapper with one field must have the ABI of that field. [`repr(transparent)`](repr-transparent.md).
- Open when an enum needs a chosen discriminant size, or loses the null pointer optimization. [`repr(u*)`, `repr(i*)`: integer types for enums](repr-u-repr-i.md).
- Open when padding between fields should disappear, and asking what references to such fields risk. [`repr(packed)`, `repr(packed(n))`](repr-packed.md).
- Open when a type needs a larger alignment, for example so that array elements never share a cache line. [`repr(align(n))`](repr-align.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
