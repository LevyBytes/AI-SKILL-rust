# The `export_name` attribute: choosing the symbol name

r[abi.export_name]

r[abi.export_name.intro]
The *`export_name` attribute* specifies the name of the symbol that will be exported on a [function](../items/functions/functions.md) or [static](../items/static-items/static-items.md).

r[abi.export_name.syntax]
The `export_name `attribute uses the [MetaNameValueStr](../attributes/meta-item-attribute-syntax.md) syntax to specify the symbol name.

```rust
#[unsafe(export_name = "exported_symbol_name")]
pub fn name_in_rust() { }
```

r[abi.export_name.unsafe]
This attribute is unsafe as a symbol with a custom name may collide with another symbol with the same name (or with a well-known symbol), leading to undefined behavior.

r[abi.export_name.duplicates]
Only the first use of `export_name` on an item has effect.

> [!NOTE]
> `rustc` lints against any use following the first with a future-compatibility warning. This may become an error in the future.

r[abi.export_name.edition2024]

> [!EDITION-2024]
> Before the 2024 edition it is allowed to use the `export_name` attribute without the `unsafe` qualification.

Source: [`abi`](https://doc.rust-lang.org/1.100.1/reference/abi.html#the-export_name-attribute).
