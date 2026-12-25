# The `automatically_derived` attribute

r[attributes.derive.automatically_derived]

r[attributes.derive.automatically_derived.intro]
The *`automatically_derived` [attribute](../items/generic-parameters/generic-parameters.md)* is used to annotate an [implementation](../items/implementations/implementations.md) to indicate that it was automatically created by a [derive macro](../macros/the-proc-macro-derive-attribute.md). It has no direct effect, but it may be used by tools and diagnostic lints to detect these automatically generated implementations.

> [!EXAMPLE]
> Given [`#[derive(Clone)]`](../../core/clone/clone-trait/deriving-clone.md) on `struct Example`, the [derive macro](../macros/the-proc-macro-derive-attribute.md) may produce:
>
> ```rust
> # struct Example;
> #[automatically_derived]
> impl ::core::clone::Clone for Example {
>     #[inline]
>     fn clone(&self) -> Self {
>         Example
>     }
> }
> ```

r[attributes.derive.automatically_derived.syntax]
The `automatically_derived` attribute uses the [MetaWord](meta-item-attribute-syntax.md) syntax.

r[attributes.derive.automatically_derived.allowed-positions]
The `automatically_derived` attribute may only be applied to an [implementation](../items/implementations/implementations.md).

> [!NOTE]
> `rustc` ignores use in other positions but lints against it. This may become an error in the future.

r[attributes.derive.automatically_derived.duplicates]
Using `automatically_derived` more than once on an implementation has the same effect as using it once.

> [!NOTE]
> `rustc` lints against any use following the first.

r[attributes.derive.automatically_derived.behavior]
The `automatically_derived` attribute has no behavior.

Source: [`derive`](https://doc.rust-lang.org/1.100.1/reference/attributes/derive.html#the-automatically_derived-attribute).
