# Modules: `mod` declarations and attributes on modules

## Modules

r[items.mod]

r[items.mod.syntax]

```grammar,items
Module ->
      `unsafe`? `mod` IDENTIFIER `;`
    | `unsafe`? `mod` IDENTIFIER `{`
        InnerAttribute*
        Item*
      `}`
```

r[items.mod.intro]
A module is a container for zero or more [items](items.md).

r[items.mod.def]
A _module item_ is a module, surrounded in braces, named, and prefixed with the keyword `mod`. A module item introduces a new, named module into the tree of modules making up a crate.

r[items.mod.nesting]
Modules can nest arbitrarily.

An example of a module:

```rust
mod math {
    type Complex = (f64, f64);
    fn sin(f: f64) -> f64 {
        /* ... */
#       unimplemented!();
    }
    fn cos(f: f64) -> f64 {
        /* ... */
#       unimplemented!();
    }
    fn tan(f: f64) -> f64 {
        /* ... */
#       unimplemented!();
    }
}
```

r[items.mod.namespace]
Modules are defined in the [type namespace](../names/namespaces.md) of the module or block where they are located.

r[items.mod.multiple-items]
It is an error to define multiple items with the same name in the same namespace within a module. See the [scopes chapter](../names/scopes/item-scopes.md) for more details on restrictions and shadowing behavior.

r[items.mod.unsafe]
The `unsafe` keyword is syntactically allowed to appear before the `mod` keyword, but it is rejected at a semantic level. This allows macros to consume the syntax and make use of the `unsafe` keyword, before removing it from the token stream.

## Attributes on modules

r[items.mod.attributes]

r[items.mod.attributes.intro]
Modules, like all items, accept outer attributes. They also accept inner attributes: either after `{` for a module with a body, or at the beginning of the source file, after the optional BOM and shebang.

r[items.mod.attributes.supported]
The built-in attributes that have meaning on a module are [`cfg`](../conditional-compilation/configuration-predicates.md), [`deprecated`](../attributes/diagnostics/the-deprecated-attribute.md#the-deprecated-attribute), [`doc`](../../rustdoc/how-to-write-documentation/the-doc-attribute/doc-text-and-included-files.md), [the lint check attributes](../attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes), [`path`](module-files-and-the-path-attribute.md#the-path-attribute), and [`no_implicit_prelude`](../names/preludes/the-no-implicit-prelude-attribute.md#the-no_implicit_prelude-attribute). Modules also accept macro attributes.

Source: [`modules`](https://doc.rust-lang.org/1.100.1/reference/items/modules.html).
