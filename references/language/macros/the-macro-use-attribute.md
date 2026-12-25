# The `macro_use` attribute

r[macro.decl.scope.macro_use]

r[macro.decl.scope.macro_use.intro]
The *`macro_use` [attribute](../items/generic-parameters/generic-parameters.md)* has two purposes: it may be used on modules to extend the scope of macros defined within them, and it may be used on [`extern crate`](../items/extern-crate-and-no-link.md) to import macros from another crate into the [`macro_use` prelude](../names/preludes/language-macro-use-and-tool-preludes.md#macro_use-prelude).

> [!EXAMPLE]
> ```rust
> #[macro_use]
> mod inner {
>     macro_rules! m {
>         () => {};
>     }
> }
> m!();
> ```
>
> ```rust,ignore
> #[macro_use]
> extern crate log;
> ```

r[macro.decl.scope.macro_use.syntax]
When used on modules, the `macro_use` attribute uses the [MetaWord](../attributes/meta-item-attribute-syntax.md) syntax.

When used on `extern crate`, it uses the [MetaWord](../attributes/meta-item-attribute-syntax.md) and [MetaListIdents](../attributes/meta-item-attribute-syntax.md) syntaxes. For more on how these syntaxes may be used, see macro.decl.scope.macro_use.prelude.

r[macro.decl.scope.macro_use.allowed-positions]
The `macro_use` attribute may be applied to modules or `extern crate`.

> [!NOTE]
> `rustc` ignores use in other positions but lints against it. This may become an error in the future.

r[macro.decl.scope.macro_use.extern-crate-self]
The `macro_use` attribute may not be used on [`extern crate self`](../items/extern-crate-and-no-link.md).

r[macro.decl.scope.macro_use.duplicates]
The `macro_use` attribute may be used any number of times on a form.

Multiple instances of `macro_use` in the [MetaListIdents](../attributes/meta-item-attribute-syntax.md) syntax may be specified. The union of all specified macros will be imported.

> [!NOTE]
> On modules, `rustc` lints against any [MetaWord](../attributes/meta-item-attribute-syntax.md) `macro_use` attributes following the first.
>
> On `extern crate`, `rustc` lints against any `macro_use` attributes that have no effect due to not importing any macros not already imported by another `macro_use` attribute. If two or more [MetaListIdents](../attributes/meta-item-attribute-syntax.md) `macro_use` attributes import the same macro, the first is linted against. If any [MetaWord](../attributes/meta-item-attribute-syntax.md) `macro_use` attributes are present, all [MetaListIdents](../attributes/meta-item-attribute-syntax.md) `macro_use` attributes are linted against. If two or more [MetaWord](../attributes/meta-item-attribute-syntax.md) `macro_use` attributes are present, the ones following the first are linted against.

r[macro.decl.scope.macro_use.mod-decl]
When `macro_use` is used on a module, the module's macro scope extends beyond the module's lexical scope.

> [!EXAMPLE]
> ```rust
> #[macro_use]
> mod inner {
>     macro_rules! m {
>         () => {};
>     }
> }
> m!(); // OK
> ```

r[macro.decl.scope.macro_use.prelude]
Specifying `macro_use` on an `extern crate` declaration in the crate root imports exported macros from that crate.

Macros imported this way are imported into the [`macro_use` prelude](../names/preludes/language-macro-use-and-tool-preludes.md#macro_use-prelude), not textually, which means that they can be shadowed by any other name. Macros imported by `macro_use` can be used before the import statement.

> [!NOTE]
> `rustc` currently prefers the last macro imported in case of conflict. Don't rely on this. This behavior is unusual, as imports in Rust are generally order-independent. This behavior of `macro_use` may change in the future.
>
> For details, see [Rust issue #148025](https://github.com/rust-lang/rust/issues/148025).

When using the [MetaWord](../attributes/meta-item-attribute-syntax.md) syntax, all exported macros are imported. When using the [MetaListIdents](../attributes/meta-item-attribute-syntax.md) syntax, only the specified macros are imported.

> [!EXAMPLE]
> 
> ```rust,ignore
> #[macro_use(lazy_static)] // Or `#[macro_use]` to import all macros.
> extern crate lazy_static;
>
> lazy_static!{}
> // self::lazy_static!{} // ERROR: lazy_static is not defined in `self`.
> ```

r[macro.decl.scope.macro_use.export]
Macros to be imported with `macro_use` must be exported with [`macro_export`](macro-export-syntax-and-path-resolution.md).

Source: [`macros-by-example`](https://doc.rust-lang.org/1.100.1/reference/macros-by-example.html#the-macro_use-attribute).
