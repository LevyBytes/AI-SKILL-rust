# The `derive` attribute

r[attributes.derive]

r[attributes.derive.intro]
The *`derive` [attribute](../items/generic-parameters/generic-parameters.md)* invokes one or more [derive macros](../macros/the-proc-macro-derive-attribute.md), allowing new [items](../items/items.md) to be automatically generated for data structures. You can create `derive` macros with [procedural macros](../macros/the-proc-macro-derive-attribute.md).

> [!EXAMPLE]
> The [`PartialEq`](../../core/cmp/partial-eq-trait/partial-eq-trait.md) derive macro emits an [implementation](../items/implementations/implementations.md) of [`PartialEq`](../../core/cmp/partial-eq-trait/partial-eq-trait.md) for `Foo<T> where T: PartialEq`. The [`Clone`](../../core/clone/clone-trait/clone-trait-and-additional-implementors.md) derive macro does likewise for [`Clone`](../../core/clone/clone-trait/clone-trait-and-additional-implementors.md).
>
> ```rust
> #[derive(PartialEq, Clone)]
> struct Foo<T> {
>     a: i32,
>     b: T,
> }
> ```
>
> The generated `impl` items are equivalent to:
>
> ```rust
> # struct Foo<T> { a: i32, b: T }
> impl<T: PartialEq> PartialEq for Foo<T> {
>     fn eq(&self, other: &Foo<T>) -> bool {
>         self.a == other.a && self.b == other.b
>     }
> }
>
> impl<T: Clone> Clone for Foo<T> {
>     fn clone(&self) -> Self {
>         Foo { a: self.a.clone(), b: self.b.clone() }
>     }
> }
> ```

r[attributes.derive.syntax]
The `derive` attribute uses the [MetaListPaths](meta-item-attribute-syntax.md) syntax to specify a list of paths to [derive macros](../macros/the-proc-macro-derive-attribute.md) to invoke.

r[attributes.derive.allowed-positions]
The `derive` attribute may only be applied to [structs](../items/structs.md), [enums](../items/enumerations/enum-syntax-and-constructors.md), and [unions](../items/unions/unions.md).

r[attributes.derive.duplicates]
The `derive` attribute may be used any number of times on an item. All derive macros listed in all attributes are invoked.

r[attributes.derive.stdlib]
The `derive` attribute is exported in the standard library as:

- [`core::derive`](../../core/macros/derive-macro.md)
- [`std::derive`](../../core/macros/derive-macro.md)
- [`core::prelude::v1::derive`](../../core/macros/derive-macro.md)
- [`std::prelude::v1::derive`](../../core/macros/derive-macro.md)

r[attributes.derive.built-in]
Built-in derives are defined in the [language prelude](../names/preludes/language-macro-use-and-tool-preludes.md). The list of built-in derives are:

- [`Clone`](../../core/clone/clone-trait/clone-trait-and-additional-implementors.md)
- [`Copy`](../../core/marker/copy-trait/copy-trait.md)
- [`Debug`](../../core/fmt/debug-trait/debug-trait.md)
- [`Default`](../../core/default-trait/default-trait.md)
- [`Eq`](../../core/cmp/eq-trait-and-derive.md)
- [`Hash`](../../core/hash/hash-trait/hash-macro.md)
- [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md)
- [`PartialEq`](../../core/cmp/partial-eq-trait/partial-eq-trait.md)
- [`PartialOrd`](../../core/cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md)

r[attributes.derive.built-in-automatically_derived]
The built-in derives include the [`automatically_derived` attribute](the-automatically-derived-attribute.md) on the implementations they generate.

r[attributes.derive.behavior]
During macro expansion, for each element in the list of derives, the corresponding derive macro expands to zero or more [items](../items/items.md).

Source: [`derive`](https://doc.rust-lang.org/1.100.1/reference/attributes/derive.html).
