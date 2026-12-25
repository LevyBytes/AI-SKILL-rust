# Generic types

- Open when asking how generics, traits and lifetimes relate before reading about one of them. [Generic Types, Traits, and Lifetimes: replacing duplicated concepts](what-generics-are-for.md).
- Open when the same loop is written twice for two lists. [Removing Duplication by Extracting a Function: Duplicated code that finds the largest number](duplicated-code-that-finds-the-largest-number.md).
- Open when following the steps from repeated code to one function with a slice parameter. [Extracting the duplicate code into a function](extracting-the-duplicate-code-into-a-function.md).
- Open when one version handles `i32` and another `char`, and both should become `largest<T>`. [Generic Data Types: two functions that differ only in their types](functions-that-differ-only-in-their-types.md).
- Open when the compiler reports E0369, binary operation `>` cannot be applied to type `&T`. [A generic `largest` function and its missing trait bound](a-generic-largest-function-and-its-missing-trait.md).
- Open when fields of `Point<T>` have one type or need two parameters `Point<T, U>`. [Generic Data Types: In Struct Definitions](in-struct-definitions.md).
- Open when reading how `Option<T>` and `Result<T, E>` are declared. [Generic Data Types: In Enum Definitions](in-enum-definitions.md).
- Open when writing `impl<T> Point<T>` for all types or `impl Point<f32>` for one. [In Method Definitions: methods on generic and concrete struct types](methods-on-generic-and-concrete-struct-types.md).
- Open when a method mixes the struct's type parameters with others that only it declares. [Methods with their own generic parameters](methods-with-their-own-generic-parameters.md).
- Open when asking whether type parameters slow a program down at run time. [Performance of Code Using Generics: monomorphization](performance-of-code-using-generics.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
