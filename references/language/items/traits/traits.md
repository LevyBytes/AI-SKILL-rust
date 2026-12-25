# Traits: declaration, trait bounds, generic traits and unsafe traits

## Traits

r[items.traits]

r[items.traits.syntax]

```grammar,items
Trait ->
    `unsafe`? `trait` IDENTIFIER GenericParams? ( `:` Bounds? )? WhereClause?
    `{`
        InnerAttribute*
        AssociatedItem*
    `}`
```

r[items.traits.intro]
A _trait_ describes an abstract interface that types can implement. This interface consists of [associated items](../associated-items/associated-items.md), which come in three varieties:

- [functions](../associated-items/associated-functions-and-methods.md#associated-functions-and-methods)
- [types](../associated-items/associated-type-declarations-and-definitions.md)
- [constants](../associated-items/associated-constants.md#associated-constants)

r[items.traits.namespace]
The trait declaration defines a trait in the [type namespace](../../names/namespaces.md) of the module or block where it is located.

r[items.traits.associated-item-namespaces]
Associated items are defined as members of the trait within their respective namespaces. Associated types are defined in the type namespace. Associated constants and associated functions are defined in the value namespace.

r[items.traits.self-param]
All traits define an implicit type parameter `Self` that refers to "the type that is implementing this interface". Traits may also contain additional type parameters. These type parameters, including `Self`, may be constrained by other traits and so forth [as usual](../generic-parameters/generic-parameters.md).

r[items.traits.impls]
Traits are implemented for specific types through separate [implementations](../implementations/implementations.md).

r[items.traits.associated-item-decls]
Trait functions may omit the function body by replacing it with a semicolon. This indicates that the implementation must define the function. If the trait function defines a body, this definition acts as a default for any implementation which does not override it. Similarly, associated constants may omit the equal sign and expression to indicate implementations must define the constant value. Associated types must never define the type, the type may only be specified in an implementation.

```rust
// Examples of associated trait items with and without definitions.
trait Example {
    const CONST_NO_DEFAULT: i32;
    const CONST_WITH_DEFAULT: i32 = 99;
    type TypeNoDefault;
    fn method_without_default(&self);
    fn method_with_default(&self) {}
}
```

r[items.traits.const-fn]
Trait functions are not allowed to be [`const`](../functions/functions.md#const-functions).

## Trait bounds

r[items.traits.bounds]

Generic items may use traits as [bounds](../../type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md) on their type parameters.

## Generic traits

r[items.traits.generic]

Type parameters can be specified for a trait to make it generic. These appear after the trait name, using the same syntax used in [generic functions](../functions/generic-functions.md#generic-functions).

```rust
trait Seq<T> {
    fn len(&self) -> u32;
    fn elt_at(&self, n: u32) -> T;
    fn iter<F>(&self, f: F) where F: Fn(T);
}
```

## Unsafe traits

r[items.traits.safety]

r[items.traits.safety.intro]
Traits items that begin with the `unsafe` keyword indicate that *implementing* the trait may be [unsafe](../../unsafety/unsafe-operations.md). It is safe to use a correctly implemented unsafe trait. The [trait implementation](../implementations/trait-implementations-and-the-orphan-rule.md) must also begin with the `unsafe` keyword.

[`Sync`](../../special-types-and-traits/send-sync-auto-traits-and-sized.md#sync) and [`Send`](../../special-types-and-traits/send-sync-auto-traits-and-sized.md#send) are examples of unsafe traits.

Source: [`traits`](https://doc.rust-lang.org/1.100.1/reference/items/traits.html).
