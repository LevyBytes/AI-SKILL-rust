# `u64` shift operator traits

- Open when a generic bound or a type error concerns a `u64` moved to the left by an amount of any integer type. [`u64`: shifting it with `Shl` and `ShlAssign`](shl-and-shl-assign-impls.md).
- Open when a value of another integer type or a `Simd<u64, N>` moves to the left and the amount is a `u64`. [Shifting other integers by a `u64` with `Shl` and `ShlAssign`](shl-and-shl-assign-other-types-impls.md).
- Open when a generic bound or a type error concerns a `u64` moved to the right by an amount of any integer type. [`u64`: shifting it with `Shr` and `ShrAssign`](shr-and-shr-assign-impls.md).
- Open when a value of another integer type or a `Simd<u64, N>` moves to the right and the amount is a `u64`. [Shifting other integers by a `u64` with `Shr` and `ShrAssign`](shr-and-shr-assign-other-types-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
