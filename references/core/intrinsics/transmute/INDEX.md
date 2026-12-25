# `transmute` and `transmute_unchecked`

- Open when bits of one type are about to be reinterpreted as another and size, validity, padding or undefined behavior matter. [`transmute`: what it does and what it requires](transmute-function.md).
- Open when an address is converted by `transmute`, also in a `const` context, where that can be undefined behavior. [`transmute`: between pointers and integers](transmute-transmutation-between-pointers.md).
- Open when a raw pointer has to become a callable function pointer or a lifetime must be extended or shortened, the few uses that need `transmute`. [`transmute`: converting to function pointers and changing lifetimes](transmuting-function-pointers-and-lifetimes.md).
- Open when a `transmute` from raw bytes to a number, between pointers and integers or between references should be replaced by a cast or `from_ne_bytes`. [`transmute`: safer alternatives for bytes, pointers and references](safer-alternatives-for-bytes-and-pointers.md).
- Open when a string, slice or vector is about to be transmuted to another element type, or `split_at_mut` is written with unsafe code. [`transmute`: safer alternatives for `&str`, slices and `Vec`](safer-alternatives-for-slices-and-vectors.md).
- Open when generic library code converts types whose sizes the compiler cannot prove equal. [`std::intrinsics::transmute_unchecked`: without the size check at compile time](transmute-unchecked-function.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
