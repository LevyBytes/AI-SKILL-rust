# SemVer: generic types and bounds

- Open when adding or dropping a requirement on a type's parameter. [Generic bounds: tightening is major, loosening is minor](tightening-and-loosening-bounds.md).
- Open when an existing type gets a parameter that has a default, as in `Foo<A = i32>`. [Minor: adding defaulted type parameters](defaulted-type-parameters.md).
- Open when a concrete field type becomes a parameter, or a parameter is split into a more general one. [Generalizing a type to use generics: minor with identical types, major with different ones](generalizing-types.md).
- Open when a function returning `impl Trait` captures another lifetime or type, or lists more of them in `use<>`. [Major: capturing more generic parameters in RPIT](captures-in-returned-impl-trait.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
