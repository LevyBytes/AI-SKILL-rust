# The `deprecated` attribute

r[attributes.diagnostics.deprecated]

r[attributes.diagnostics.deprecated.intro]
The *`deprecated` attribute* marks an item as deprecated. `rustc` will issue
warnings on use of `#[deprecated]` items. `rustdoc` will show item
deprecation, including the `since` version and `note`, if available.

r[attributes.diagnostics.deprecated.syntax]
The `deprecated` attribute has several forms:

- `deprecated` --- Issues a generic message.
- `deprecated = "message"` --- Includes the given string in the deprecation
  message.
- [MetaListNameValueStr](../meta-item-attribute-syntax.md) syntax with two optional fields:
  - `since` --- Specifies a version number when the item was deprecated. `rustc`
    does not currently interpret the string, but external tools like [Clippy](https://github.com/rust-lang/rust-clippy)
    may check the validity of the value.
  - `note` --- Specifies a string that should be included in the deprecation
    message. This is typically used to provide an explanation about the
    deprecation and preferred alternatives.

r[attributes.diagnostics.deprecated.allowed-positions]
The `deprecated` attribute may be applied to any [item](../../items/items.md), [trait item](../../items/traits/traits.md), [enum
variant](../../items/enumerations/enum-syntax-and-constructors.md), [struct field](../../items/structs.md), [external block item](../../items/external-blocks/external-blocks.md), or [macro definition](../../macros/macros-and-macro-rules-syntax.md). It
cannot be applied to [trait implementation items](../../items/implementations/trait-implementations-and-the-orphan-rule.md). When applied to an item
containing other items, such as a [module](../../items/modules.md) or [implementation](../../items/implementations/implementations.md), all child
items inherit the deprecation attribute.

Here is an example:

```rust
#[deprecated(since = "5.2.0", note = "foo was rarely used. Users should instead use bar")]
pub fn foo() {}

pub fn bar() {}
```

The [RFC](https://github.com/rust-lang/rfcs/blob/master/text/1270-deprecation.md) contains motivations and more details.

Source: [`diagnostics`](https://doc.rust-lang.org/1.100.1/reference/attributes/diagnostics.html#the-deprecated-attribute).
