# Advanced Traits

- Open when a trait leaves a placeholder such as `type Item` for implementors. [Advanced Traits: Defining Traits with Associated Types, as in `Iterator`](the-associated-type-of-iterator.md).
- Open when choosing between `trait Iterator<T>` and `type Item`. [Associated types compared with generics](associated-types-compared-with-generics.md).
- Open when two `Point` values should be added with `+`. [Using Default Generic Parameters and Operator Overloading: overloading the + operator with `Add`](overloading-the-operator-with-add.md).
- Open when adding meters to millimeters, or giving a type parameter a default. [Setting the `Rhs` default type parameter of `Add`](setting-the-rhs-default-type-parameter-of-add.md).
- Open when `person.fly()` runs the inherent method although two traits define one too. [Disambiguating Between Identically Named Methods: Two traits and a type with the same method name](two-traits-and-a-type-with-the-same-method-name.md).
- Open when writing `Pilot::fly(&person)` to pick an implementation. [Choosing a trait's method with its name](choosing-a-traits-method-with-its-name.md).
- Open when `Dog::baby_name()` calls the type's own function and the trait's is wanted. [Associated functions with the same name](associated-functions-with-the-same-name.md).
- Open when writing `<Dog as Animal>::baby_name()` after E0790 asks which implementation is meant. [Fully qualified syntax for associated functions](fully-qualified-syntax-for-associated-functions.md).
- Open when a trait's default method prints `self` and so relies on another trait being implemented. [Using Supertraits: a trait that requires `Display`](a-trait-that-requires-display.md).
- Open when the compiler reports E0277 because `Point` lacks the trait that `OutlinePrint` relies on. [Implementing `Display` to satisfy a supertrait](implementing-display-to-satisfy-a-supertrait.md).
- Open when `Display` is wanted on `Vec<T>` and the orphan rule forbids it. [Implementing External Traits with the Newtype Pattern](implementing-external-traits-with-the-newtype.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
