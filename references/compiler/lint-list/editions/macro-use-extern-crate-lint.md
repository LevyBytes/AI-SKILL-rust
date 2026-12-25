# `macro_use_extern_crate` lint (allowed by default)

The `macro_use_extern_crate` lint detects the use of the [`macro_use` attribute](../../../language/macros/the-macro-use-attribute.md#the-macro_use-attribute).

## Example

```rust,ignore (needs extern crate)
#![deny(macro_use_extern_crate)]

#[macro_use]
extern crate serde_json;

fn main() {
    let _ = json!{{}};
}
```

This will produce:

```text
error: applying the `#[macro_use]` attribute to an `extern crate` item is deprecated
 --> src/main.rs:3:1
  |
3 | #[macro_use]
  | ^^^^^^^^^^^^
  |
  = help: remove it and import macros at use sites with a `use` item instead
note: the lint level is defined here
 --> src/main.rs:1:9
  |
1 | #![deny(macro_use_extern_crate)]
  |         ^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

The [`macro_use` attribute](../../../language/macros/the-macro-use-attribute.md#the-macro_use-attribute) on an [`extern crate`](../../../language/items/extern-crate-and-no-link.md) item causes
macros in that external crate to be brought into the prelude of the
crate, making the macros in scope everywhere. As part of the efforts
to simplify handling of dependencies in the [2018 edition](../../../editions/rust-2018/no-more-extern-crate.md#no-more-extern-crate), the use of
`extern crate` is being phased out. To bring macros from extern crates
into scope, it is recommended to use a [`use` import](../../../language/items/use-declarations/use-declarations.md).

This lint is "allow" by default because this is a stylistic choice
that has not been settled, see [issue #52043](https://github.com/rust-lang/rust/issues/52043) for more information.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#macro-use-extern-crate).
