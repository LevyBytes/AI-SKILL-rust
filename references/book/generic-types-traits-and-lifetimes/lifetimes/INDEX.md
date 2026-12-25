# Lifetimes

- Open when the compiler reports E0597, borrowed value does not live long enough. [Validating References with Lifetimes: Dangling References](dangling-references.md).
- Open when seeing the scopes `'a` and `'b` that decide whether a borrow is valid. [The Borrow Checker](the-borrow-checker.md).
- Open when a function returns one of two references and E0106 says a lifetime specifier is missing. [Generic Lifetimes in Functions](generic-lifetimes-in-functions.md).
- Open when writing `&'a str` or `&'a mut i32` and asking whether it changes how long a value lives. [Lifetime Annotation Syntax](lifetime-annotation-syntax.md).
- Open when writing `fn longest<'a>(x: &'a str, y: &'a str) -> &'a str` and calling it with values of different scopes. [In Function Signatures: Lifetime annotations on the `longest` function](lifetime-annotations-on-the-longest-function.md).
- Open when a returned reference is used after one of the inputs was dropped. [A result that outlives one of its arguments](a-result-that-outlives-one-of-its-arguments.md).
- Open when only some parameters need an annotation, or a function returns a reference to its own local value. [Relationships between the lifetimes of parameters and return values](relationships.md).
- Open when a struct should hold a string slice or another reference. [Validating References with Lifetimes: In Struct Definitions](lifetimes-in-struct-definitions.md).
- Open when a function that takes and returns `&str` compiles without any `'a`. [Lifetime Elision: Why some references need no annotation](why-some-references-need-no-annotation.md).
- Open when working out by hand which lifetimes the compiler infers for a signature. [The three lifetime elision rules](the-three-lifetime-elision-rules.md).
- Open when writing `impl<'a>` for a struct with references. [Validating References with Lifetimes: In Method Definitions](lifetimes-in-method-definitions.md).
- Open when an error message suggests `'static`, or asking how long string literals live. [The Static Lifetime: `'static`](the-static-lifetime.md).
- Open when a signature needs `<'a, T>` and a `where` clause together. [Generic Type Parameters, Trait Bounds, and Lifetimes in one function](generic-parameters-bounds-and-lifetimes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
