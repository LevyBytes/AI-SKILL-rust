# The `crate_name` attribute

r[crate.crate_name]

r[crate.crate_name.general]
The *`crate_name` [attribute](attributes/attributes.md)* may be applied at the crate level to specify the name of the crate with the [MetaNameValueStr](attributes/meta-item-attribute-syntax.md) syntax.

```rust
#![crate_name = "mycrate"]
```

r[crate.crate_name.restriction]
The crate name must not be empty, and must only contain [Unicode alphanumeric](../core/primitive-types/char-type/unicode-properties/is-alphabetic-is-numeric-and-is-alphanumeric.md) or `_` (U+005F) characters.

Source: [`crates-and-source-files`](https://doc.rust-lang.org/1.100.1/reference/crates-and-source-files.html#the-crate_name-attribute).
