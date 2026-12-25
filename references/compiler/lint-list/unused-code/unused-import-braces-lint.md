# `unused_import_braces` lint (allowed by default)

The `unused_import_braces` lint catches unnecessary braces around an
imported item.

## Example

```rust,compile_fail
#![deny(unused_import_braces)]
use test::{A};

pub mod test {
    pub struct A;
}
# fn main() {}
```

This will produce:

```text
error: braces around A is unnecessary
 --> lint_example.rs:2:1
  |
2 | use test::{A};
  | ^^^^^^^^^^^^^^
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(unused_import_braces)]
  |         ^^^^^^^^^^^^^^^^^^^^
```

## Explanation

If there is only a single item, then remove the braces (`use test::A;`
for example).

This lint is "allow" by default because it is only enforcing a
stylistic choice.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#unused-import-braces).
