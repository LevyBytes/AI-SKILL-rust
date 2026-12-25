# Major: adding `non_exhaustive` to an existing enum, variant, or struct with no private fields

Making items [`#[non_exhaustive]`](../../../../language/attributes/declaring-non-exhaustive-types.md#the-non_exhaustive-attribute) changes how they may
be used outside the crate where they are defined:

- Non-exhaustive structs and enum variants cannot be constructed
  using [struct literal](../../../../language/statements-and-expressions/expressions/struct-expressions.md) syntax, including [functional update syntax](../../../../language/statements-and-expressions/expressions/field-values-and-functional-update-syntax.md#functional-update-syntax).
- Pattern matching on non-exhaustive structs requires `..` and
  matching on enums does not count towards exhaustiveness.
- Casting enum variants to their discriminant with `as` is not allowed.

Structs with private fields cannot be constructed using [struct literal](../../../../language/statements-and-expressions/expressions/struct-expressions.md) syntax
regardless of whether [`#[non_exhaustive]`](../../../../language/attributes/declaring-non-exhaustive-types.md#the-non_exhaustive-attribute) is used.
Adding [`#[non_exhaustive]`](../../../../language/attributes/declaring-non-exhaustive-types.md#the-non_exhaustive-attribute) to such a struct is not
a breaking change.

The full example is in [adding-non-exhaustive-example.rs](../../../../../assets/cargo/adding-non-exhaustive-example.rs), 58 lines. It is marked `ignore` upstream.

Mitigation strategies:

* Mark structs, enums, and enum variants as
  [`#[non_exhaustive]`](../../../../language/attributes/declaring-non-exhaustive-types.md#the-non_exhaustive-attribute) when first introducing them,
  rather than adding [`#[non_exhaustive]`](../../../../language/attributes/declaring-non-exhaustive-types.md#the-non_exhaustive-attribute) later on.

Source: [`semver`](https://doc.rust-lang.org/1.100.1/cargo/reference/semver.html#attr-adding-non-exhaustive).
