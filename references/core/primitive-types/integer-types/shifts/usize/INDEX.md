# `usize` shift operator traits

- Open when a generic bound or a type error concerns a `usize` moved to the left by an amount of any integer type. [`usize`: shifting it with `Shl` and `ShlAssign`](shl-and-shl-assign-impls.md).
- Open when a value of another integer type or a `Simd<usize, N>` moves to the left and the amount is a `usize`. [Shifting other integers by a `usize` with `Shl` and `ShlAssign`](shl-and-shl-assign-other-types-impls.md).
- Open when a `Wrapping` value moves to the left or its amount has the wrong type. [Shifting `Wrapping` integers by a `usize` with `Shl` and `ShlAssign`](shl-and-shl-assign-wrapping-impls.md).
- Open when a generic bound or a type error concerns a `usize` moved to the right by an amount of any integer type. [`usize`: shifting it with `Shr` and `ShrAssign`](shr-and-shr-assign-impls.md).
- Open when a value of another integer type or a `Simd<usize, N>` moves to the right and the amount is a `usize`. [Shifting other integers by a `usize` with `Shr` and `ShrAssign`](shr-and-shr-assign-other-types-impls.md).
- Open when a `Wrapping` value moves to the right or its amount has the wrong type. [Shifting `Wrapping` integers by a `usize` with `Shr` and `ShrAssign`](shr-and-shr-assign-wrapping-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
