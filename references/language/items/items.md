# Items: the kinds of items and where they can be declared

r[items]

r[items.syntax]

```grammar,items
Item ->
    OuterAttribute* ( VisItem | MacroItem )

VisItem ->
    Visibility?
    (
        Module
      | ExternCrate
      | UseDeclaration
      | Function
      | TypeAlias
      | Struct
      | Enumeration
      | Union
      | ConstantItem
      | StaticItem
      | Trait
      | Implementation
      | ExternBlock
    )

MacroItem ->
      MacroInvocationSemi
    | MacroRulesDefinition
```

r[items.intro]
An _item_ is a component of a crate. Items are organized within a crate by a nested set of [modules](modules.md). Every crate has a single "outermost" anonymous module; all further items within the crate have [paths](../names/paths/simple-paths.md) within the module tree of the crate.

r[items.static-def]
Items are entirely determined at compile-time, generally remain fixed during execution, and may reside in read-only memory.

r[items.kinds]
There are several kinds of items:

* [modules](modules.md)
* [`extern crate` declarations](extern-crate-and-no-link.md)
* [`use` declarations](use-declarations/use-declarations.md)
* [function definitions](functions/functions.md)
* [type alias definitions](type-aliases.md)
* [struct definitions](structs.md)
* [enumeration definitions](enumerations/enum-syntax-and-constructors.md)
* [union definitions](unions/unions.md)
* [constant items](constant-items/constant-items.md)
* [static items](static-items/static-items.md)
* [trait definitions](traits/traits.md)
* [implementations](implementations/implementations.md)
* [`extern` blocks](external-blocks/external-blocks.md)

r[items.locations]
Items may be declared in the [root of the crate](../crates-and-source-files.md), a [module](modules.md), or a [block expression](../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md).

r[items.associated-locations]
A subset of items, called [associated items](associated-items/associated-items.md), may be declared in [traits](traits/traits.md) and [implementations](implementations/implementations.md).

r[items.extern-locations]
A subset of items, called external items, may be declared in [`extern` blocks](external-blocks/external-blocks.md).

r[items.decl-order]
Items may be defined in any order, with the exception of [`macro_rules`](../macros/macros-and-macro-rules-syntax.md) which has its own scoping behavior.

r[items.name-resolution]
[Name resolution](../names/name-resolution/stages-of-name-resolution.md) of item names allows items to be defined before or after where the item is referred to in the module or block.

See [item scopes](../names/scopes/item-scopes.md#item-scopes) for information on the scoping rules of items.

Source: [`items`](https://doc.rust-lang.org/1.100.1/reference/items.html).
