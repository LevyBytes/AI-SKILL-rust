# External blocks: declaring items from another language

r[items.extern]

r[items.extern.syntax]

```grammar,items
ExternBlock ->
    `unsafe`?[^unsafe-2024] `extern` Abi? `{`
        InnerAttribute*
        ExternalItem*
    `}`

ExternalItem ->
    OuterAttribute* (
        MacroInvocationSemi
      | Visibility? StaticItem
      | Visibility? Function
    )
```

r[items.extern.intro]
External blocks provide _declarations_ of items that are not _defined_ in the current crate and are the basis of Rust's foreign function interface. These are akin to unchecked imports.

r[items.extern.allowed-kinds]
Two kinds of item _declarations_ are allowed in external blocks: [functions](../functions/functions.md) and [statics](../static-items/static-items.md).

r[items.extern.safety]
Calling unsafe functions or accessing unsafe statics that are declared in external blocks is only allowed in an [`unsafe` context](../../unsafety/the-unsafe-keyword.md).

r[items.extern.namespace]
The external block defines its functions and statics in the [value namespace](../../names/namespaces.md) of the module or block where it is located.

r[items.extern.unsafe-required]
The `unsafe` keyword is semantically required to appear before the `extern` keyword on external blocks.

r[items.extern.edition2024]

> [!EDITION-2024]
> Prior to the 2024 edition, the `unsafe` keyword is optional. The `safe` and `unsafe` item qualifiers are only allowed if the external block itself is marked as `unsafe`.

[^unsafe-2024]: Starting with the 2024 Edition, the `unsafe` keyword is required semantically.

Source: [`external-blocks`](https://doc.rust-lang.org/1.100.1/reference/items/external-blocks.html).
