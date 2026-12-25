# The `no_mangle` attribute: exporting a symbol under its source name

r[abi.no_mangle]

r[abi.no_mangle.intro]
The *`no_mangle` [attribute](../attributes/attributes.md)* disables the standard symbol name mangling on a [function](../items/functions/functions.md) or [static](../items/static-items/static-items.md). The symbol for the item is the item's identifier.

> [!EXAMPLE]
> ```rust
> #[unsafe(no_mangle)]
> extern "C" fn foo() {}
> ```

r[abi.no_mangle.syntax]
The `no_mangle` attribute uses the [MetaWord](../attributes/meta-item-attribute-syntax.md) syntax.

r[abi.no_mangle.allowed-positions]
The `no_mangle` attribute may only be applied to:

- [Static items](../items/static-items/static-items.md)
- [Free functions](../items/functions/functions.md)
- [Inherent associated functions](../items/associated-items/associated-functions-and-methods.md)
- [Trait impl functions](../items/implementations/trait-implementations-and-the-orphan-rule.md)

> [!NOTE]
> `rustc` lints against use in other positions. This may become an error in the future.

r[abi.no_mangle.closures]
The `no_mangle` attribute may not be used with a [closure](../statements-and-expressions/expressions/closure-expressions.md).

r[abi.no_mangle.generics]
The `no_mangle` attribute may not be used on an item with generic parameters.

r[abi.no_mangle.duplicates]
Only the first use of `no_mangle` on an item has effect.

> [!NOTE]
> `rustc` lints against any use following the first.

r[abi.no_mangle.export_name]
When the `no_mangle` and [`export_name`](the-export-name-attribute.md) attributes are both applied to the same item, the symbol name from `export_name` is used, and `no_mangle` has no effect.

> [!NOTE]
> `rustc` lints against this combination.

r[abi.no_mangle.unsafe]
The `no_mangle` attribute must be marked with [`unsafe`](../attributes/attributes.md) because an unmangled symbol may collide with another symbol with the same name (or with a well-known symbol), leading to undefined behavior.

r[abi.no_mangle.edition2024]

> [!EDITION-2024]
> Before the 2024 edition, it is allowed to use the `no_mangle` attribute without `unsafe`.

r[abi.no_mangle.publicly-exported]
In addition to disabling name mangling, the `no_mangle` attribute causes the symbol to be publicly exported from the produced library or object file, similar to the [`used`](the-used-attribute.md) attribute.

r[abi.no_mangle.ascii-only]
The `no_mangle` attribute may only be used on items with a name that contains only ASCII characters.

Source: [`abi`](https://doc.rust-lang.org/1.100.1/reference/abi.html#the-no_mangle-attribute).
