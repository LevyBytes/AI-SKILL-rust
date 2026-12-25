# `impl Trait` types

- Open when writing `impl Trait`, and asking in which positions it is accepted. [Impl trait: syntax and limitations](syntax-and-limitations.md).
- Open when a function takes `impl Trait`, and callers cannot name the type as in `foo::<usize>(1)`. [Anonymous type parameters: `impl Trait` in argument position](anonymous-type-parameters.md).
- Open when returning a closure or iterator without naming its type or boxing it. [Abstract return types, and return-position `impl Trait` in traits and trait implementations](abstract-return-types.md).
- Open when a returned `impl Trait` keeps a borrow alive, and the captured lifetimes must be limited. [Capturing generic parameters: automatic capturing and precise capturing with `use<..>`](capturing-generic-parameters.md).
- Open when deciding whether the caller or the function chooses the return type. [Differences between generics and `impl Trait` in return position](differences-between-generics-and-impl-trait.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
