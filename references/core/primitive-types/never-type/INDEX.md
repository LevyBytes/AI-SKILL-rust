# Primitive type `never`: `!`

- Open when a function is declared with `-> !`, or when asking why `return`, `break` and `panic!` have a type. [Primitive type `never`: code that does not return](never-type.md).
- Open when asking why a `match` arm that returns, breaks or panics fits beside arms of another type. [Primitive type `never`: coercion of `!` to any type](never-to-any-coercion.md).
- Open when an operation cannot fail but a trait asks for an error type, or a variant should be impossible to build. [Primitive type `never`: infallible errors with `Result<T, !>` and disabled enum variants](infallible-errors-and-disabling-enum-variants.md).
- Open when deciding whether your own trait should cover `!`, and how to write the method bodies. [Primitive type `never`: implementing traits for `!`](implementing-traits.md).
- Open when `todo!()` in a function that returns `impl Trait` fails to compile because `!` does not implement it. [Primitive type `never`: `!` as `impl Trait`](as-impl-trait.md).
- Open when a bound or conversion depends on which traits `never` implements. [Traits implemented by `never`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
