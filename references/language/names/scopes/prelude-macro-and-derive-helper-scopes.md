# Prelude scopes, `macro_rules` scopes and derive macro helper attributes

## Prelude scopes

r[names.scopes.prelude]

r[names.scopes.prelude.intro]
[Preludes](../preludes/standard-library-prelude.md) bring entities into scope of every module. The entities are not members of the module, but are implicitly queried during [name resolution](../name-resolution/stages-of-name-resolution.md).

r[names.scopes.prelude.shadow]
The prelude names may be shadowed by declarations in a module.

r[names.scopes.prelude.layers]
The preludes are layered such that one shadows another if they contain entities of the same name. The order that preludes may shadow other preludes is the following where earlier entries may shadow later ones:

1. [Extern prelude](../preludes/extern-prelude-and-no-std.md)
2. [Tool prelude](../preludes/language-macro-use-and-tool-preludes.md#tool-prelude)
3. [`macro_use` prelude](../preludes/language-macro-use-and-tool-preludes.md#macro_use-prelude)
4. [Standard library prelude](../preludes/standard-library-prelude.md#standard-library-prelude)
5. [Language prelude](../preludes/language-macro-use-and-tool-preludes.md#language-prelude)

## `macro_rules` scopes

r[names.scopes.macro_rules]

The scope of `macro_rules` macros is described in the [Macros By Example](../../macros/macros-and-macro-rules-syntax.md) chapter. The behavior depends on the use of the [`macro_use`](../../macros/the-macro-use-attribute.md#the-macro_use-attribute) and [`macro_export`](../../macros/macro-export-syntax-and-path-resolution.md) attributes.

## Derive macro helper attributes

r[names.scopes.derive]

r[names.scopes.derive.scope]
[Derive macro helper attributes](../../macros/derive-macro-helper-attributes.md) are in scope in the item where their corresponding [`derive` attribute](../../attributes/the-derive-attribute.md) is specified. The scope extends from just after the `derive` attribute to the end of the item. 

r[names.scopes.derive.shadow]
Helper attributes shadow other attributes of the same name in scope.

Source: [`scopes`](https://doc.rust-lang.org/1.100.1/reference/names/scopes.html#prelude-scopes).
