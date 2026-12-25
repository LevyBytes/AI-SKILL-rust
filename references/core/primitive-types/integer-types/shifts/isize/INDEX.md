# `isize` shift operator traits

- Open when a generic bound or a type error concerns an `isize` moved to the left by an amount of any integer type. [`isize`: shifting it with `Shl` and `ShlAssign`](shl-and-shl-assign-impls.md).
- Open when a value of another integer type or a `Simd<isize, N>` moves to the left and the amount is an `isize`. [Shifting other integers by an `isize` with `Shl` and `ShlAssign`](shl-and-shl-assign-other-types-impls.md).
- Open when a generic bound or a type error concerns an `isize` moved to the right by an amount of any integer type. [`isize`: shifting it with `Shr` and `ShrAssign`](shr-and-shr-assign-impls.md).
- Open when a value of another integer type or a `Simd<isize, N>` moves to the right and the amount is an `isize`. [Shifting other integers by an `isize` with `Shr` and `ShrAssign`](shr-and-shr-assign-other-types-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
