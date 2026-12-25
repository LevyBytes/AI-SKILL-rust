# `use` Paths: what can be imported

r[items.use.path]

r[items.use.path.intro]
The [paths](../../names/paths/simple-paths.md) that are allowed in a `use` item follow the [SimplePath](../../names/paths/simple-paths.md) grammar and are similar to the paths that may be used in an expression. They may create bindings for:

* Nameable [items](../items.md)
* [Enum variants](../enumerations/enum-syntax-and-constructors.md)
* [Built-in types](../../type-system/types/types.md)
* [Attributes](../../attributes/attributes.md)
* [Derive macros](../../macros/the-proc-macro-derive-attribute.md)
* [`macro_rules`](../../macros/macros-and-macro-rules-syntax.md)

r[items.use.path.disallowed]
They cannot import [associated items](../associated-items/associated-items.md), [generic parameters](../generic-parameters/generic-parameters.md), [local variables](../../memory-allocation-and-variables.md), paths with [`Self`](../../names/paths/self-module.md#self), or [tool attributes](../../attributes/active-inert-and-tool-attributes.md#tool-attributes). More restrictions are described below.

r[items.use.path.namespace]
`use` will create bindings for all [namespaces](../../names/namespaces.md) from the imported entities, with the exception that a `self` import will only import from the type namespace (as described below). For example, the following illustrates creating bindings for the same name in two namespaces:

```rust
mod stuff {
    pub struct Foo(pub i32);
}

// Imports the `Foo` type and the `Foo` constructor.
use stuff::Foo;

fn example() {
    let ctor = Foo; // Uses `Foo` from the value namespace.
    let x: Foo = ctor(123); // Uses `Foo` From the type namespace.
}
```

r[items.use.path.edition2018]

> [!EDITION-2018]
> In the 2015 edition, `use` paths are relative to the crate root. For example:
>
> ```rust,edition2015
> mod foo {
>     pub mod example { pub mod iter {} }
>     pub mod baz { pub fn foobaz() {} }
> }
> mod bar {
>     // Resolves `foo` from the crate root.
>     use foo::example::iter;
>     // The `::` prefix explicitly resolves `foo`
>     // from the crate root.
>     use ::foo::baz::foobaz;
> }
>
> # fn main() {}
> ```
>
> The 2015 edition does not allow use declarations to reference the [extern prelude](../../names/preludes/extern-prelude-and-no-std.md). Thus, [`extern crate`](../extern-crate-and-no-link.md) declarations are still required in 2015 to reference an external crate in a `use` declaration. Beginning with the 2018 edition, `use` declarations can specify an external crate dependency the same way `extern crate` can.

Source: [`use-declarations`](https://doc.rust-lang.org/1.100.1/reference/items/use-declarations.html#use-paths).
