# Generics

- Open when declaring `struct SingleGen<T>(T)` and leaving out or stating its type. [Generics: types with parameters](generics.md).
- Open when calling a function with an explicit `::<char>` or an inferred type parameter. [Generic functions](functions.md).
- Open when writing `impl<T> GenVal<T>` or an `impl` for one concrete type. [Generic implementation blocks](implementation.md).
- Open when a trait takes a type parameter and is implemented for all `T` and `U`. [Generic traits](traits.md).
- Open when a function should accept only types that implement `Display` or a trait of your own. [Bounds on type parameters](bounds.md).
- Open when a marker trait without methods should restrict a function. [Testcase: empty bounds](empty-bounds.md).
- Open when one parameter must implement both `Debug` and `Display`. [Multiple bounds with `+`](multiple-bounds.md).
- Open when bounds are clearer after the signature, or one applies to `Option<T>` rather than `T`. [Where clauses](where-clauses.md).
- Open when years and days should not be mixed up in a function call. [New Type Idiom](new-type-idiom.md).
- Open when a function over a generic container must repeat type parameters it does not use. [Associated items: The Problem and Associated types](associated-types.md).
- Open when two values with equal data should count as different types at compile time. [Phantom type parameters with `PhantomData`](phantom-type-parameters.md).
- Open when inches and millimeters should be added only to their own unit through `Add`. [Testcase: unit clarification with a phantom type parameter](unit-clarification-with-phantom-types.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
