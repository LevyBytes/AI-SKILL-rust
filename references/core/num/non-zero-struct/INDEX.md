# `std::num::NonZero` struct, with its methods and trait implementations

- Open when relying on the size, alignment or ABI of a non-zero integer, or when `T` should be a type of your own. [`std::num::NonZero<T>`: layout, `Option<NonZero<T>>` and allowed types](non-zero-struct.md).
- Open when a plain integer becomes non-zero with an `Option` or in `unsafe` code, or when the primitive is needed back. [`NonZero`: creating and reading a value with `new`, `new_unchecked` and `get`](new-new-unchecked-and-get.md).
- Open when an integer is changed in place through a reference that must keep it from becoming zero. [`NonZero`: viewing `&mut T` as `&mut NonZero<T>` with `from_mut` and `from_mut_unchecked`](from-mut-and-from-mut-unchecked.md).
- Open when calling a method of `NonZero` on an integer from `i8` to `usize`, such as `BITS`, `unsigned_abs` and `from_str_radix`. [`NonZero` integers: methods](integer-methods/INDEX.md).
- Open when a `NonZero` value changes its integer type, or a plain integer becomes one through a trait. [`NonZero` conversions](conversions/INDEX.md).
- Open when decimal text becomes a `NonZero` integer with `parse` or `from_str`. [`NonZero` parsing with `FromStr`](parsing/INDEX.md).
- Open when an unsigned integer is divided by a `NonZero` value and needs no check for a zero divisor. [Division by `NonZero`](division/INDEX.md).
- Open when a generic bound asks a non-zero type for `Hash`, `Ord`, `Copy`, `Send` or `Display`, or combines values with `|`, unary `-` or `/`. [`NonZero`: `BitOr`, `Neg`, division, comparison, marker and formatting impls](operator-comparison-and-formatting-impls.md).
- Open when a generic bound asks a non-zero type for range iteration or an unwind safety marker. [`NonZero`: `Step`, `TrustedStep`, `UnwindSafe` and `RefUnwindSafe` impls](step-and-unwind-safe-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
