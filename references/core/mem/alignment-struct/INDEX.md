# `std::mem::Alignment` struct and its methods

- Open when an alignment should be stored in a type that can only hold powers of two. [`std::mem::Alignment` struct and its deprecated alias `std::ptr::Alignment`](alignment-struct.md).
- Open when code starts from the smallest alignment, one byte. [`Alignment`: `MIN` and `Default`](min-and-default.md).
- Open when the alignment of a type or of a borrowed value is wanted as a typed power of two. [`Alignment`: `of` and `of_val`](of-and-of-val.md).
- Open when the value is known only through a raw pointer that may be a slice or trait object. [`Alignment`: `of_val_raw`](of-val-raw.md).
- Open when a `usize` must be checked for being a power of two or is promised to be one. [`Alignment`: `new` and `new_unchecked`](new-and-new-unchecked.md).
- Open when the byte count is needed as an ordinary or non-zero integer. [`Alignment`: `as_usize`, `as_nonzero_usize` and deprecated `as_nonzero`](as-usize-and-as-nonzero.md).
- Open when the exponent of the power of two is wanted instead of the byte count. [`Alignment`: `log2`](log2.md).
- Open when an address or size must be rounded down with a bitwise operation. [`Alignment`: `mask`](mask.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
