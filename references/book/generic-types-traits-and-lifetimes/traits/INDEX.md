# Traits

- Open when several types should offer the same method signatures, such as `summarize`. [Defining Shared Behavior with Traits: Defining a Trait](defining-a-trait.md).
- Open when writing `impl Summary for NewsArticle` with its own method bodies. [Implementing a Trait on a Type: implementing `Summary` on two types](implementing-summary-on-two-types.md).
- Open when a method is not found until the trait is imported, or implementing a foreign trait on a foreign type is refused. [Calling trait methods and the orphan rule](calling-trait-methods-and-the-orphan-rule.md).
- Open when implementors should be able to keep or override a ready-made method body. [Using Default Implementations: A default method implementation in a trait](a-default-method-implementation-in-a-trait.md).
- Open when most behavior can be given once if each type supplies one small method. [Default methods that call required methods](default-methods-that-call-required-methods.md).
- Open when a function should accept any type that implements a trait. [Using Traits as Parameters with `impl Trait`](using-traits-as-parameters.md).
- Open when two arguments must share one type, a parameter needs several traits, or a signature has become hard to read. [Trait Bound Syntax: `T: Trait`, `+` and `where` Clauses](trait-bound-syntax.md).
- Open when a function returns `impl Trait`, or its branches return two different types and it does not compile. [Returning Types That Implement Traits](returning-types-that-implement-traits.md).
- Open when a method should exist only for types that implement `Display` and `PartialOrd`, or meeting a blanket implementation. [Using Trait Bounds to Conditionally Implement Methods](using-trait-bounds-to-conditionally-implement.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
