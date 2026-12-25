# Attributes on functions and attributes on function parameters

## Attributes on functions

r[items.fn.attributes]

r[items.fn.attributes.intro]
[Outer attributes](../../attributes/attributes.md) are allowed on functions. [Inner attributes](../../attributes/attributes.md) are allowed directly after the `{` inside its body [block](../../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md).

This example shows an inner attribute on a function. The function is documented with just the word "Example".

```rust
fn documented() {
    #![doc = "Example"]
}
```

> [!NOTE]
> Except for lints, it is idiomatic to only use outer attributes on function items.

r[items.fn.attributes.builtin-attributes]
The attributes that have meaning on a function are:

- [`cfg_attr`](../../conditional-compilation/the-cfg-attr-attribute.md#the-cfg_attr-attribute)
- [`cfg`](../../conditional-compilation/the-cfg-attribute.md)
- [`cold`](../../attributes/code-generation/the-cold-attribute.md#the-cold-attribute)
- [`deprecated`](../../attributes/diagnostics/the-deprecated-attribute.md#the-deprecated-attribute)
- [`doc`](../../../rustdoc/how-to-write-documentation/the-doc-attribute/doc-text-and-included-files.md)
- [`export_name`](../../application-binary-interface/the-export-name-attribute.md)
- [`inline`](../../attributes/code-generation/the-inline-attribute.md#the-inline-attribute)
- [`link_section`](../../application-binary-interface/the-link-section-attribute.md)
- [`must_use`](../../attributes/diagnostics/must-use-syntax-messages-and-types.md)
- [`no_mangle`](../../application-binary-interface/the-no-mangle-attribute.md)
- [Lint check attributes](../../attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes)
- [Procedural macro attributes](../../macros/an-attribute-macro-and-what-it-does.md)
- [Testing attributes](../../attributes/testing/the-test-attribute.md)

## Attributes on function parameters

r[items.fn.param-attributes]

r[items.fn.param-attributes.intro]
[Outer attributes](../../attributes/attributes.md) are allowed on function parameters and the permitted [built-in attributes](../../attributes/built-in-attributes-index.md#built-in-attributes-index) are restricted to `cfg`, `cfg_attr`, `allow`, `warn`, `deny`, and `forbid`.

```rust
fn len(
    #[cfg(windows)] slice: &[u16],
    #[cfg(not(windows))] slice: &[u8],
) -> usize {
    slice.len()
}
```

r[items.fn.param-attributes.parsed-attributes]
Inert helper attributes used by procedural macro attributes applied to items are also allowed but be careful to not include these inert attributes in your final `TokenStream`.

For example, the following code defines an inert `some_inert_attribute` attribute that is not formally defined anywhere and the `some_proc_macro_attribute` procedural macro is responsible for detecting its presence and removing it from the output token stream.

```rust,ignore
#[some_proc_macro_attribute]
fn foo_oof(#[some_inert_attribute] arg: u8) {
}
```

Source: [`functions`](https://doc.rust-lang.org/1.100.1/reference/items/functions.html#attributes-on-functions).
