# SemVer: traits and implementations

- Open when a public trait gets a new method, type or constant that implementors lack or that clashes with another trait's name. [Adding a trait item: major without a default, possibly-breaking with one](adding-trait-items.md).
- Open when altering the arguments, bounds or return type of a trait method, even in a way that looks more general. [Major: any change to trait item signatures](trait-item-signatures.md).
- Open when users hold the trait as `dyn Trait` and a new item would forbid that. [Major: adding a trait item that makes the trait non-object safe](trait-item-that-breaks-object-safety.md).
- Open when making an existing trait generic without breaking the implementations and bounds that name it. [Trait type parameters: major without a default, minor with one](trait-type-parameters.md).
- Open when a new method on a type could take priority over a trait method that users already call. [Possibly-breaking change: adding any inherent items](adding-inherent-items.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
