# Unsafety

- Open when asking which actions the compiler refuses outside an `unsafe` block. [Unsafety: the operations that need `unsafe`](unsafe-operations.md).
- Open when it matters who states a safety contract and who promises to keep it. [The `unsafe` keyword on functions, blocks, traits, extern blocks and attributes](the-unsafe-keyword.md).
- Open when reviewing unsafe code against the list, such as data races, broken aliasing rules, invalid values or a wrong ABI. [Behavior considered undefined](behavior-considered-undefined.md).
- Open when a rule about undefined behavior uses one of these pointer terms. [Pointed-to bytes, places based on misaligned pointers and dangling pointers](misaligned-and-dangling-pointers.md).
- Open when unsafe code produces a `bool`, `char`, enum, integer or `fn` pointer, and the values that type allows must be checked. [Invalid values: primitive types, enums, structs and references](invalid-values-by-type.md).
- Open when unsafe code builds a slice or `dyn Trait` pointer from parts, breaks a restricted range, or reads a pointer as an integer in a constant. [Invalid values: wide pointer metadata, `NonNull` ranges and const contexts](invalid-metadata-ranges-and-const-provenance.md).
- Open when asking whether deadlocks, leaks, overflow or wrong `Hash` implementations break memory safety. [Behavior not considered `unsafe`](behavior-not-considered-unsafe.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
