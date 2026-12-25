# `std::cmp::PartialEq` trait, with its methods

- Open when `==` should work on a type, and symmetry and transitivity must hold. [`std::cmp::PartialEq` trait](partial-eq-trait.md).
- Open when a local type is compared with one from the standard library, and it matters which side has the impl. [`PartialEq`: implementations that involve another crate's type](implementing-for-foreign-types.md).
- Open when two structs or enum values should be equal exactly when all their fields are. [`PartialEq`: what `#[derive]` compares](deriving-partial-eq.md).
- Open when two values count as equal when only some of their fields match. [`PartialEq`: implementing it by hand](implementing-partial-eq.md).
- Open when `==` should accept another type on the right, and symmetry must be kept. [`PartialEq`: comparing two different types](comparing-two-different-types.md).
- Open when the methods behind `==` and `!=` are called directly or overridden. [`PartialEq`: `eq` and `ne`](eq-and-ne.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
