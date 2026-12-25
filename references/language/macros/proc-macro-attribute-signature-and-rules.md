# The `proc_macro_attribute` attribute: signature and rules of use

r[macro.proc.attribute.syntax]
The `proc_macro_attribute` attribute uses the [MetaWord](../attributes/meta-item-attribute-syntax.md) syntax.

r[macro.proc.attribute.allowed-positions]
The `proc_macro_attribute` attribute may only be applied to a `pub` function of type `fn(TokenStream, TokenStream) -> TokenStream` where [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) comes from the [`proc_macro` crate](../conditional-compilation/test-debug-assertions-proc-macro-and-panic.md). It must have the ["Rust" ABI](../items/functions/extern-function-qualifier.md). No other function qualifiers are allowed. It must be located in the root of the crate.

r[macro.proc.attribute.duplicates]
The `proc_macro_attribute` attribute may only be specified once on a function.

r[macro.proc.attribute.namespace]
The `proc_macro_attribute` attribute defines the attribute in the [macro namespace](../names/namespaces.md) in the root of the crate with the same name as the function.

r[macro.proc.attribute.use-positions]
Attribute macros can only be used on:

- [Items](../items/items.md)
- Items in [`extern` blocks](../items/external-blocks/external-blocks.md)
- Inherent and trait [implementations](../items/implementations/implementations.md)
- [Trait definitions](../items/traits/traits.md)

r[macro.proc.attribute.inner]
Attribute macros cannot be used as an [inner attribute](../attributes/attributes.md).

r[macro.proc.attribute.outline-mod]
For any [outline modules](../items/module-files-and-the-path-attribute.md) present in the macro's input, only the tokens of the module declaration are passed; the file contents of the module are not loaded or included in the input.

r[macro.proc.attribute.behavior]
The first [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) parameter is the delimited token tree following the attribute's name but not including the outer delimiters. If the applied attribute contains only the attribute name or the attribute name followed by empty delimiters, the [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) is empty.

The second [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) is the rest of the [item](../items/items.md), including other [attributes](../attributes/attributes.md) on the [item](../items/items.md).

The item to which the attribute is applied is replaced by the zero or more items in the returned [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md).

Source: [`procedural-macros`](https://doc.rust-lang.org/1.100.1/reference/procedural-macros.html#the-proc_macro_attribute-attribute).
