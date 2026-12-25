# SemVer: function signatures

- Open when the number of arguments of a public function changes. [Major: adding/removing function parameters](adding-or-removing-parameters.md).
- Open when callers may name types explicitly with turbofish syntax such as `foo::<u8>`. [Possibly-breaking: introducing a new function type parameter](new-type-parameter.md).
- Open when a concrete argument becomes `impl Trait` or `T` and existing calls should still compile, apart from inference failures. [Minor: generalizing a function to use generics (supporting original type)](generic-parameter-that-accepts-the-original-type.md).
- Open when the new generic signature no longer accepts or returns exactly what callers use today. [Major: generalizing a function to use generics with type mismatch](generic-parameter-with-type-mismatch.md).
- Open when removing `unsafe` from a public function, or when callers then see the `unused_unsafe` lint. [Minor: making an `unsafe` function safe](making-an-unsafe-function-safe.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
