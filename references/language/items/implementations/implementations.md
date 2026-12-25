# Implementations: syntax, the two kinds and their attributes

r[items.impl]

r[items.impl.syntax]

```grammar,items
Implementation -> InherentImpl | TraitImpl

InherentImpl ->
    `impl` GenericParams? Type WhereClause? `{`
        InnerAttribute*
        AssociatedItem*
    `}`

TraitImpl ->
    `unsafe`? `impl` GenericParams? `!`? TypePath `for` Type
    WhereClause?
    `{`
        InnerAttribute*
        AssociatedItem*
    `}`
```

r[items.impl.intro]
An _implementation_ is an item that associates items with an _implementing type_. Implementations are defined with the keyword `impl` and contain functions that belong to an instance of the type that is being implemented or to the type statically.

r[items.impl.kinds]
There are two types of implementations:

- inherent implementations
- [trait](../traits/traits.md) implementations

## Attributes on implementations

r[items.impl.attributes]

Implementations may contain outer [attributes](../../attributes/attributes.md) before the `impl` keyword and inner [attributes](../../attributes/attributes.md) inside the brackets that contain the associated items. Inner attributes must come before any associated items. The attributes that have meaning here are [`cfg`](../../conditional-compilation/configuration-predicates.md), [`deprecated`](../../attributes/diagnostics/the-deprecated-attribute.md#the-deprecated-attribute), [`doc`](../../../rustdoc/how-to-write-documentation/the-doc-attribute/doc-text-and-included-files.md), and [the lint check attributes](../../attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes).

Source: [`implementations`](https://doc.rust-lang.org/1.100.1/reference/items/implementations.html).
