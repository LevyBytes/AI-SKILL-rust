# `std::clone::Clone` trait

- Open when a type needs explicit duplication, or it is unclear whether a closure or function pointer has it. [`std::clone::Clone` trait and its built-in implementors](clone-trait-and-additional-implementors.md).
- Open when `#[derive(Clone)]` is applied to a struct, also one with a generic parameter. [`Clone`: the derive macro](deriving-clone.md).
- Open when the derive adds an unwanted `T: Clone` bound, or a `Copy` type needs the matching implementation. [`Clone`: implementing it by hand](implementing-clone.md).
- Open when a duplicate must compare equal to the original, as map and set keys require. [`Clone`: consistency with `PartialEq`, `Eq` and `Hash`](consistency-with-partial-eq-and-eq.md).
- Open when a value is duplicated, or copied over an existing one to reuse its allocation. [`Clone`: `clone` and `clone_from`](clone-and-clone-from.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
