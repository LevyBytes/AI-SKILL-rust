# The `link_name` attribute

r[items.extern.attributes.link_name]

r[items.extern.attributes.link_name.intro]
The *`link_name` [attribute](../../attributes/attributes.md)* may be applied to declarations inside an `extern` block to specify the symbol to import for the given function or static.

> [!EXAMPLE]
> ```rust
> unsafe extern "C" {
>     #[link_name = "actual_symbol_name"]
>     safe fn name_in_rust();
> }
> ```

r[items.extern.attributes.link_name.syntax]
The `link_name` attribute uses the [MetaNameValueStr](../../attributes/meta-item-attribute-syntax.md) syntax.

r[items.extern.attributes.link_name.invalid-names]
The symbol name must not be the empty string or contain any `U+0000` (NUL) bytes.

r[items.extern.attributes.link_name.allowed-positions]
The `link_name` attribute may only be applied to a function or static item in an `extern` block.

> [!NOTE]
> `rustc` ignores use in other positions but lints against it. This may become an error in the future.

r[items.extern.attributes.link_name.duplicates]
Only the first use of `link_name` on an item has effect.

> [!NOTE]
> `rustc` lints against any use following the first with a future-compatibility warning. This may become an error in the future.

r[items.extern.attributes.link_name.link_ordinal]
The `link_name` attribute may not be used with the [`link_ordinal`](the-link-ordinal-attribute.md) attribute.

Source: [`external-blocks`](https://doc.rust-lang.org/1.100.1/reference/items/external-blocks.html#the-link_name-attribute).
