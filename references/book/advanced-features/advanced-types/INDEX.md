# Advanced Types

- Open when units should not be mixed up, or a wrapper should hide an inner type's API. [Advanced Types: Type Safety and Abstraction with the Newtype Pattern](type-safety-with-the-newtype-pattern.md).
- Open when a type like `Box<dyn Fn() + Send + 'static>` is repeated in many places. [Type Synonyms and Type Aliases: Shortening long types with a type alias](shortening-long-types-with-a-type-alias.md).
- Open when a module repeats the same error type in every `Result`. [The `Result` alias in `std::io`](the-result-alias-in-std-io.md).
- Open when one arm returns a number and the other leaves the iteration. [The Never Type That Never Returns: why `continue` fits any `match` arm type](why-continue-fits-any-match-arm-type.md).
- Open when asking how `unwrap` type-checks, or what type a `loop` without `break` has. [`panic!` and endless loops as the never type](panic-and-endless-loops-as-the-never-type.md).
- Open when `str` or `dyn Trait` is used without a pointer, or a parameter needs `?Sized`. [Dynamically Sized Types and the `Sized` Trait](dynamically-sized-types-and-the-sized-trait.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
