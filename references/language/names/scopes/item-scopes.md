# Scopes: item scopes

## Scopes

r[names.scopes]

r[names.scopes.intro]
A *scope* is the region of source text where a named [entity](../names-and-explicitly-declared-entities.md) may be referenced with that name. The following sections provide details on the scoping rules and behavior, which depend on the kind of entity and where it is declared. The process of how names are resolved to entities is described in the [name resolution](../name-resolution/stages-of-name-resolution.md) chapter. More information on "drop scopes" used for the purpose of running destructors may be found in the [destructors](../../type-system/destructors/destructors.md) chapter.

## Item scopes

r[names.scopes.items]

r[names.scopes.items.module]
The name of an [item](../../items/items.md) declared directly in a [module](../../items/modules.md) has a scope that extends from the start of the module to the end of the module. These items are also members of the module and can be referred to with a [path](../paths/simple-paths.md) leading from their module.

r[names.scopes.items.statement]
The name of an item declared as a [statement](../../statements-and-expressions/statements/statements.md) has a scope that extends from the start of the block the item statement is in until the end of the block.

r[names.scopes.items.duplicate]
It is an error to introduce an item with a duplicate name of another item in the same [namespace](../namespaces.md) within the same module or block. [Asterisk glob imports](../../items/use-declarations/use-declarations.md) have special behavior for dealing with duplicate names and shadowing, see the linked chapter for more details.

r[names.scopes.items.shadow-prelude]
Items in a module may shadow items in a [prelude](prelude-macro-and-derive-helper-scopes.md#prelude-scopes).

r[names.scopes.items.nested-modules]
Item names from outer modules are not in scope within a nested module. A [path](../paths/simple-paths.md) may be used to refer to an item in another module.

### Associated item scopes

r[names.scopes.associated-items]

r[names.scopes.associated-items.scope]
[Associated items](../../items/associated-items/associated-items.md) are not scoped and can only be referred to by using a [path](../paths/simple-paths.md) leading from the type or trait they are associated with. [Methods](../../items/associated-items/methods-and-the-type-of-self.md) can also be referred to via [call expressions](../../statements-and-expressions/expressions/call-expressions.md).

r[names.scopes.associated-items.duplicate]
Similar to items within a module or block,  it is an error to introduce an item within a trait or implementation that is a duplicate of another item in the trait or impl in the same namespace.

Source: [`scopes`](https://doc.rust-lang.org/1.100.1/reference/names/scopes.html).
