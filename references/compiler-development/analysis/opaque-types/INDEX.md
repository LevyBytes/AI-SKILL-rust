# Opaque types (`impl Trait`)

- Open when an alias such as `type Foo = impl Bar` should expose only traits, or its desugaring matters. [Opaque types: type alias `impl Trait`](type-alias-impl-trait.md).
- Open when asking which functions, children or siblings may fix the concrete type of an opaque alias. [Opaque types: defining use sites](defining-use-sites.md).
- Open when changing how type checking, queries or borrowck find the concrete type behind an opaque type. [Inferring the hidden type of `impl Trait`](hidden-type-inference/INDEX.md).
- Open when borrowck rejects a defining use because of the lifetimes or generic arguments it names. [Region restrictions on opaque type arguments](region-restrictions/INDEX.md).
- Open when trait methods that return `impl Trait` or are `async fn` are lowered to synthetic associated types. [Return-position `impl Trait` in traits (RPITIT)](return-position-impl-trait-in-trait/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
