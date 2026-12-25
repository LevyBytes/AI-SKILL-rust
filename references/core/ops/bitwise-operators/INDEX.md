# Overloading bitwise and shift operators

- Open when the operator `&` should intersect flags or sets of a custom type. [`std::ops::BitAnd` trait](bit-and-trait.md).
- Open when the type that AND returns must be named, or its results on `bool` and integers checked. [`BitAnd`: `Output` and `bitand`](bit-and-output-and-bitand-method.md).
- Open when the operator `|` should unite flags or sets of a custom type. [`std::ops::BitOr` trait](bit-or-trait.md).
- Open when the type that OR returns must be named, or its results on `bool` and integers checked. [`BitOr`: `Output` and `bitor`](bit-or-output-and-bitor-method.md).
- Open when the operator `^` should toggle flags or take the symmetric difference of a custom type. [`std::ops::BitXor` trait](bit-xor-trait.md).
- Open when the type that XOR returns must be named, or its results on `bool` and integers checked. [`BitXor`: `Output` and `bitxor`](bit-xor-output-and-bitxor-method.md).
- Open when implementing, calling or bounding on `Not`, the unary logical negation operator `!`. [`std::ops::Not` trait](not-trait.md).
- Open when implementing, calling or bounding on `Shl`, the left shift operator `<<`. [`std::ops::Shl` trait](shl-trait.md).
- Open when implementing, calling or bounding on `Shr`, the right shift operator `>>`. [`std::ops::Shr` trait](shr-trait.md).
- Open when implementing, calling or bounding on `BitAndAssign`, the bitwise AND assignment operator `&=`. [`std::ops::BitAndAssign` trait](bit-and-assign-trait.md).
- Open when the results of `&=` on `bool` and integers should be checked by example. [`BitAndAssign`: the `bitand_assign` method](bit-and-assign-method.md).
- Open when implementing, calling or bounding on `BitOrAssign`, the bitwise OR assignment operator `|=`. [`std::ops::BitOrAssign` trait](bit-orassign-trait.md).
- Open when implementing, calling or bounding on `BitXorAssign`, the bitwise XOR assignment operator `^=`. [`std::ops::BitXorAssign` trait](bit-xor-assign-trait.md).
- Open when implementing, calling or bounding on `ShlAssign`, the left shift assignment operator `<<=`. [`std::ops::ShlAssign` trait](shl-assign-trait.md).
- Open when implementing, calling or bounding on `ShrAssign`, the right shift assignment operator `>>=`. [`std::ops::ShrAssign` trait](shr-assign-trait.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
