# Namespaces: types, values, macros, lifetimes and labels

r[names.namespaces]

r[names.namespaces.intro]
A *namespace* is a logical grouping of declared [names](names-and-explicitly-declared-entities.md). Names are segregated into separate namespaces based on the kind of entity the name refers to. Namespaces allow the occurrence of a name in one namespace to not conflict with the same name in another namespace.

There are several different namespaces that each contain different kinds of entities. The use of a name will look for the declaration of that name in different namespaces, based on the context, as described in the [name resolution](name-resolution/stages-of-name-resolution.md) chapter.

r[names.namespaces.kinds]
The following is a list of namespaces, with their corresponding entities:

* Type Namespace
    * [Module declarations](../items/modules.md)
    * [External crate declarations](../items/extern-crate-and-no-link.md)
    * [External crate prelude](preludes/extern-prelude-and-no-std.md) items
    * [Struct](../items/structs.md), [union](../items/unions/unions.md), [enum](../items/enumerations/enum-syntax-and-constructors.md), enum variant declarations
    * [Trait item declarations](../items/traits/traits.md)
    * [Type aliases](../items/type-aliases.md)
    * [Associated type declarations](../items/associated-items/associated-type-declarations-and-definitions.md)
    * Built-in types: [boolean](../type-system/types/boolean-type.md), [numeric](../type-system/types/numeric-types.md), [`char`](../type-system/types/character-type.md), and [`str`](../type-system/types/string-slice-type.md)
    * [Generic type parameters](../items/generic-parameters/generic-parameters.md)
    * [`Self` type](paths/self-type.md)
    * [Tool attribute modules](../attributes/active-inert-and-tool-attributes.md#tool-attributes)
* Value Namespace
    * [Function declarations](../items/functions/functions.md)
    * [Constant item declarations](../items/constant-items/constant-items.md)
    * [Static item declarations](../items/static-items/static-items.md)
    * [Struct constructors](../items/structs.md)
    * [Enum variant constructors](../items/enumerations/enum-syntax-and-constructors.md)
    * [`Self` constructors](paths/self-type.md)
    * [Generic const parameters](../items/generic-parameters/const-generic-parameters-and-allowed-types.md)
    * [Associated const declarations](../items/associated-items/associated-constants.md#associated-constants)
    * [Associated function declarations](../items/associated-items/associated-functions-and-methods.md#associated-functions-and-methods)
    * Local bindings --- [`let`](../statements-and-expressions/statements/item-and-let-declaration-statements.md#let-statements), [`if let`](../statements-and-expressions/expressions/if-expressions/if-let-patterns.md#if-let-patterns), [`while let`](../statements-and-expressions/expressions/loop-expressions/while-let-patterns.md#while-let-patterns), [`for`](../statements-and-expressions/expressions/loop-expressions/iterator-loops.md), [`match`](../statements-and-expressions/expressions/match-expressions/scrutinee-and-arms.md) arms, [function parameters](../items/functions/function-parameters-and-body.md#function-parameters), [closure parameters](../statements-and-expressions/expressions/closure-expressions.md)
    * Captured [closure](../statements-and-expressions/expressions/closure-expressions.md) variables
* Macro Namespace
    * [`macro_rules` declarations](../macros/macros-and-macro-rules-syntax.md)
    * [Built-in attributes](../attributes/built-in-attributes-index.md#built-in-attributes-index)
    * [Tool attributes](../attributes/active-inert-and-tool-attributes.md#tool-attributes)
    * [Function-like procedural macros](../macros/the-proc-macro-attribute.md)
    * [Derive macros](../macros/the-proc-macro-derive-attribute.md)
    * [Derive macro helpers](../macros/derive-macro-helper-attributes.md)
    * [Attribute macros](../macros/an-attribute-macro-and-what-it-does.md)
* Lifetime Namespace
    * [Generic lifetime parameters](../items/generic-parameters/generic-parameters.md)
* Label Namespace
    * [Loop labels](../statements-and-expressions/expressions/loop-expressions/loop-labels.md#loop-labels)
    * [Block labels](../statements-and-expressions/expressions/loop-expressions/labeled-block-expressions.md)

An example of how overlapping names in different namespaces can be used unambiguously:

```rust
// Foo introduces a type in the type namespace and a constructor in the value
// namespace.
struct Foo(u32);

// The `Foo` macro is declared in the macro namespace.
macro_rules! Foo {
    () => {};
}

// `Foo` in the `f` parameter type refers to `Foo` in the type namespace.
// `'Foo` introduces a new lifetime in the lifetime namespace.
fn example<'Foo>(f: Foo) {
    // `Foo` refers to the `Foo` constructor in the value namespace.
    let ctor = Foo;
    // `Foo` refers to the `Foo` macro in the macro namespace.
    Foo!{}
    // `'Foo` introduces a label in the label namespace.
    'Foo: loop {
        // `'Foo` refers to the `'Foo` lifetime parameter, and `Foo`
        // refers to the type namespace.
        let x: &'Foo Foo;
        // `'Foo` refers to the label.
        break 'Foo;
    }
}
```

Source: [`namespaces`](https://doc.rust-lang.org/1.100.1/reference/names/namespaces.html).
