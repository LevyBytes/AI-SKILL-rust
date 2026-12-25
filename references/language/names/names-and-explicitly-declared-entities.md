# Names and explicitly declared entities

## Names

r[names]

r[names.intro]
An *entity* is a language construct that can be referred to in some way within the source program, usually via a [path](paths/simple-paths.md). Entities include [types](../type-system/types/types.md), [items](../items/items.md), [generic parameters](../items/generic-parameters/generic-parameters.md), [variable bindings](../patterns/patterns.md), [loop labels](../statements-and-expressions/expressions/loop-expressions/loop-labels.md#loop-labels), [lifetimes](../lexical-structure/lifetimes-and-loop-labels.md#lifetimes-and-loop-labels), [fields](../statements-and-expressions/expressions/field-access-expressions.md), [attributes](../attributes/attributes.md), and [lints](../attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes).

A *declaration* is a syntactical construct that can introduce a *name* to refer to an entity. Entity names are valid within a [*scope*](scopes/item-scopes.md) --- a region of source text where that name may be referenced.

Some entities are [explicitly declared](#explicitly-declared-entities) in the source code, and some are [implicitly declared](implicitly-declared-entities.md#implicitly-declared-entities) as part of the language or compiler extensions.

[*Paths*](paths/simple-paths.md) are used to refer to an entity, possibly in another module or type.

Lifetimes and loop labels use a [dedicated syntax](../lexical-structure/lifetimes-and-loop-labels.md#lifetimes-and-loop-labels) using a leading quote.

Names are segregated into different [*namespaces*](namespaces.md), allowing entities in different namespaces to share the same name without conflict.

[*Name resolution*](name-resolution/stages-of-name-resolution.md) is the compile-time process of tying paths, identifiers, and labels to entity declarations.

Access to certain names may be restricted based on their [*visibility*](visibility-and-privacy.md).

## Explicitly declared entities

r[names.explicit]

r[names.explicit.list]
Entities that explicitly introduce a name in the source code are:

r[names.explicit.item-decl]

* [Items](../items/items.md):
    * [Module declarations](../items/modules.md)
    * [External crate declarations](../items/extern-crate-and-no-link.md)
    * [Use declarations](../items/use-declarations/use-declarations.md)
    * [Function declarations](../items/functions/functions.md) and [function parameters](../items/functions/function-parameters-and-body.md#function-parameters)
    * [Type aliases](../items/type-aliases.md)
    * [struct](../items/structs.md), [union](../items/unions/unions.md), [enum](../items/enumerations/enum-syntax-and-constructors.md), enum variant declarations, and their named fields
    * [Constant item declarations](../items/constant-items/constant-items.md)
    * [Static item declarations](../items/static-items/static-items.md)
    * [Trait item declarations](../items/traits/traits.md) and their [associated items](../items/associated-items/associated-items.md)
    * [External block items](../items/external-blocks/external-blocks.md)
    * [`macro_rules` declarations](../macros/macros-and-macro-rules-syntax.md) and [matcher metavariables](../macros/metavariables-and-fragment-specifiers.md)
    * [Implementation](../items/implementations/implementations.md) associated items

r[names.explicit.expr]

* [Expressions](../statements-and-expressions/expressions/expressions.md):
    * [Closure](../statements-and-expressions/expressions/closure-expressions.md) parameters
    * [`while let`](../statements-and-expressions/expressions/loop-expressions/while-let-patterns.md#while-let-patterns) pattern bindings
    * [`for`](../statements-and-expressions/expressions/loop-expressions/iterator-loops.md) pattern bindings
    * [`if let`](../statements-and-expressions/expressions/if-expressions/if-let-patterns.md#if-let-patterns) pattern bindings
    * [`match`](../statements-and-expressions/expressions/match-expressions/scrutinee-and-arms.md) pattern bindings
    * [Loop labels](../statements-and-expressions/expressions/loop-expressions/loop-labels.md#loop-labels)

r[names.explicit.generics]

* [Generic parameters](../items/generic-parameters/generic-parameters.md)

r[names.explicit.higher-ranked-bounds]

* [Higher ranked trait bounds](../type-system/trait-and-lifetime-bounds/higher-ranked-trait-bounds.md)

r[names.explicit.binding]

* [`let` statement](../statements-and-expressions/statements/item-and-let-declaration-statements.md#let-statements) pattern bindings

r[names.explicit.macro_use]

* The [`macro_use` attribute](../macros/the-macro-use-attribute.md#the-macro_use-attribute) can introduce macro names from another crate

r[names.explicit.macro_export]

* The [`macro_export` attribute](../macros/macro-export-syntax-and-path-resolution.md) can introduce an alias for the macro into the crate root

r[names.explicit.macro-invocation]
Additionally, [macro invocations](../macros/where-macros-can-be-invoked.md) and [attributes](../attributes/attributes.md) can introduce names by expanding to one of the above items.

Source: [`names`](https://doc.rust-lang.org/1.100.1/reference/names.html).
