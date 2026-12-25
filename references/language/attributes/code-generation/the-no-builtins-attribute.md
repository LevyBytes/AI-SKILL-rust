# The `no_builtins` attribute

r[attributes.codegen.no_builtins]

r[attributes.codegen.no_builtins.intro]
The *`no_builtins` [attribute](../attributes.md)* disables optimization of certain code patterns related to calls to library functions that are assumed to exist.

> [!EXAMPLE]
> ```rust
> #![no_builtins]
> ```

r[attributes.codegen.no_builtins.syntax]
The `no_builtins` attribute uses the [MetaWord](../meta-item-attribute-syntax.md) syntax.

r[attributes.codegen.no_builtins.allowed-positions]
The `no_builtins` attribute can only be applied to the crate root.

r[attributes.codegen.no_builtins.duplicates]
Only the first use of the `no_builtins` attribute has effect.

> [!NOTE]
> `rustc` lints against any use following the first.

Source: [`codegen`](https://doc.rust-lang.org/1.100.1/reference/attributes/codegen.html#the-no_builtins-attribute).
