# Type casts with `as`

- Open when the compiler calls a cast non-primitive, and the table of permitted pairs is needed. [Type cast expressions: which casts `as` allows](type-cast-expressions.md).
- Open when truncation, sign extension, `NaN` or saturation decides the result. [Numeric cast: between integers and from floats](numeric-casts-between-integers-and-from-floats.md).
- Open when a large integer or an `f64` loses precision and the rounding must be known. [Numeric cast: from integers to floats and between floats](numeric-casts-to-floats.md).
- Open when turning a variant, `bool` or `char` into a number, or a byte into a character. [Enum cast, primitive to integer cast and `u8` to `char` cast](enum-bool-char-and-u8-casts.md).
- Open when storing a pointer in a `usize`, or making one from a number and dereferencing it. [Pointer to address cast and address to pointer cast](pointer-and-address-casts.md).
- Open when changing the element type of a raw pointer, and its length metadata is kept or lost. [Pointer-to-pointer cast: between sized and slice types](pointer-casts-between-sized-and-slice-types.md).
- Open when a `*const dyn Trait` changes its auto traits, principal trait or lifetime. [Pointer-to-pointer cast: between trait objects](pointer-casts-between-trait-objects.md).
- Open when casting `*const dyn Trait<T>` to other arguments, or a slice pointer to a wrapper struct. [Pointer-to-pointer cast: structs with an unsized tail, and generic arguments of trait objects](pointer-casts-with-generics-and-unsized-tails.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
