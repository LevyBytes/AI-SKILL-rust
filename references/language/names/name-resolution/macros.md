# Expansion-time name resolution: macros and the order of scopes

r[names.resolution.expansion.macros]

r[names.resolution.expansion.macros.intro]
Macros are resolved by iterating through the available scopes to find the available candidates. Macros are split into two sub-namespaces, one for function-like macros, and the other for attributes and derives. Resolution candidates from the incorrect sub-namespace are ignored.

r[names.resolution.expansion.macros.visitation-order]
The available scope kinds are visited in the following order. Each of these scope kinds represent one or more scopes.

* [Derive helpers](../../macros/derive-macro-helper-attributes.md)
* [Textual scope macros](../../macros/textual-scope-of-macro-rules-macros.md)
* [Path-based scope macros](../../macros/scoping-lookup-order.md)
* [`macro_use` prelude](../preludes/language-macro-use-and-tool-preludes.md)
* [Standard library prelude](../preludes/standard-library-prelude.md)
* [Builtin attributes](../preludes/language-macro-use-and-tool-preludes.md)

> [!NOTE]
> The compiler will attempt to resolve derive helpers that are used before their associated macro introduces them into scope. This scope is visited after the scope for resolving derive helper candidates that are correctly in scope. This behavior is slated for removal.
>
> For more info see [derive helper scope](../../macros/derive-macro-helper-attributes.md).

> [!NOTE]
> This visitation order may change in the future, such as interleaving the visitation of textual and path-based scope candidates based on their lexical scopes.

> [!EDITION-2018]
> Starting in edition 2018 the `#[macro_use]` prelude is not visited when [`#[no_implicit_prelude]`](../preludes/the-no-implicit-prelude-attribute.md) is present.

r[names.resolution.expansion.macros.reserved-names]
The names `cfg` and `cfg_attr` are reserved in the macro attribute [sub-namespace](../sub-namespaces.md).

Source: [`name-resolution`](https://doc.rust-lang.org/1.100.1/reference/names/name-resolution.html#macros).
