# `std::num::Wrapping` struct, with its methods and trait implementations

- Open when deciding between this wrapper and the `wrapping_*` methods, or when reading the value back through `.0`. [`std::num::Wrapping<T>`: the type and its inner value](wrapping-struct.md).
- Open when a trait bound or an operand type of an operator on `Wrapping` values must be checked. [Operator traits implemented by `Wrapping`](operator-implementations/INDEX.md).
- Open when calling a method of `Wrapping` on an integer from `i8` to `usize`, such as `MIN`, `reverse_bits` and `is_negative`. [`Wrapping` integers: methods](integer-methods/INDEX.md).
- Open when a generic bound asks `Wrapping` for `Hash`, `Ord`, `Copy` or `Display`, or an iterator of such values is added up. [`Wrapping`: comparison, `Default`, formatting, `Sum` and `Product` impls](comparison-formatting-and-iterator-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
