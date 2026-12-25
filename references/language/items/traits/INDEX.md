# Traits

- Open when defining a trait, giving it type parameters, or marking it `unsafe` to implement. [Traits: declaration, trait bounds, generic traits and unsafe traits](traits.md).
- Open when `dyn Trait` is refused and each method, supertrait and associated item must be checked against the list. [Dyn compatibility: the rules a trait must meet](which-traits-are-dyn-compatible.md).
- Open when comparing a trait that cannot become a trait object with working and failing code. [Examples of dyn-incompatible traits](examples-of-dyn-incompatible-traits.md).
- Open when one trait requires another, or when a method of the required trait is called through the subtrait. [Supertraits](supertraits.md).
- Open when a method declaration without a body uses `mut`, `&x` or an argument without a name. [Parameter patterns in trait methods](parameter-patterns.md).
- Open when a macro produces `pub` in front of a trait method, which the compiler rejects only after expansion. [Item visibility inside traits](item-visibility.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
