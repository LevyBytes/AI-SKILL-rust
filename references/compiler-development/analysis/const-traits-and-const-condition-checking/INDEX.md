# Const traits and const condition checking

- Open when a `const Tr` or `[const] Tr` bound becomes a predicate that either solver must prove. [The `HostEffect` predicate and how it is proven](host-effect-predicate.md).
- Open when a call from a const context must check `[const]` bounds, or such a check is missing somewhere. [The `const_conditions` query and its enforcement](const-conditions-and-their-enforcement.md).
- Open when a `[const]` supertrait or associated type bound may be assumed by users of the trait. [`explicit_implied_const_bounds` on associated types and traits](explicit-implied-const-bounds.md).
- Open when the standard library constifies a large trait without making every default method const. [Const traits: the `#[rustc_non_const_trait_method]` attribute](rustc-non-const-trait-method-attribute.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
