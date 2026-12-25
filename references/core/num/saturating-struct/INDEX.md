# `std::num::Saturating` struct, with its methods and trait implementations

- Open when deciding between this wrapper and the `saturating_*` methods, or when reading the value back through `.0`. [`std::num::Saturating<T>`: the type and its inner value](saturating-struct.md).
- Open when a trait bound or an operand type of an operator on `Saturating` values must be checked. [Operator traits implemented by `Saturating`](operator-implementations/INDEX.md).
- Open when calling a method of `Saturating` on an integer from `i8` to `usize`, such as `MIN`, `reverse_bits` and `is_negative`. [`Saturating` integers: methods](integer-methods/INDEX.md).
- Open when `sum()` folds saturating `u8`, `u16` or `u32` values and the code relies on whether it stops early. [`Saturating`: `Sum` over iterators of `u8`, `u16` and `u32`](sum-for-u8-u16-and-u32.md).
- Open when `sum()` folds saturating `u64`, `u128` or `usize` values and the code relies on whether it stops early. [`Saturating`: `Sum` over iterators of `u64`, `u128` and `usize`](sum-for-u64-u128-and-usize.md).
- Open when `product()` folds saturating `u8`, `u16` or `u32` values and the code relies on whether it stops early. [`Saturating`: `Product` over iterators of `u8`, `u16` and `u32`](product-for-u8-u16-and-u32.md).
- Open when `product()` folds saturating `u64`, `u128` or `usize` values and the code relies on whether it stops early. [`Saturating`: `Product` over iterators of `u64`, `u128` and `usize`](product-for-u64-u128-and-usize.md).
- Open when a generic bound asks `Saturating` for `Hash`, `Ord`, `Copy` or `Display`, or an iterator of such values is added up. [`Saturating`: comparison, `Default`, formatting, `Sum` and `Product` impls](comparison-formatting-and-iterator-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
