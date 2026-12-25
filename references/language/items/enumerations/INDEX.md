# Enumerations

- Open when declaring an `enum` with unit, tuple or struct variants. [Enumerations: syntax and constructors](enum-syntax-and-constructors.md).
- Open when an `enum` carries no data and its category decides whether casts or explicit values are allowed. [Field-less enums and unit-only enums, and building variants](field-less-enums-and-unit-only-enums.md).
- Open when giving variants numbers such as `A = 1`, or when asking which number an unmarked variant gets. [Discriminants: representation, explicit and implicit values](explicit-and-implicit-discriminants.md).
- Open when the compiler rejects duplicate or overflowing variant numbers, or generic parameters in them. [Assigning discriminant values: restrictions](discriminant-restrictions.md).
- Open when reading the number of a variant, or comparing variants without their data. [Accessing discriminant: `mem::discriminant`, `as` casts and pointer casts](accessing-discriminants.md).
- Open when an `enum` has no variants and therefore no value can exist. [Zero-variant enums](zero-variant-enums.md).
- Open when a macro produces `pub` in front of a variant or field, which the compiler rejects only after expansion. [Variant visibility](variant-visibility.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
