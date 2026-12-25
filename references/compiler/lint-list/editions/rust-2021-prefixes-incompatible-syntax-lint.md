# `rust_2021_prefixes_incompatible_syntax` lint (allowed by default)

The `rust_2021_prefixes_incompatible_syntax` lint detects identifiers that will be parsed as a
prefix instead in Rust 2021.

## Example

```rust,edition2018,compile_fail
#![deny(rust_2021_prefixes_incompatible_syntax)]

macro_rules! m {
    (z $x:expr) => ();
}

m!(z"hey");
```

This will produce:

```text
error: `z` is parsed as a prefix in Rust 2021 and onward
 --> lint_example.rs:8:4
  |
8 | m!(z"hey");
  |    ^
  |
  = warning: this changes meaning in Rust 2021
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2021/reserving-syntax.html>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(rust_2021_prefixes_incompatible_syntax)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: consider inserting whitespace here to avoid this
  |
8 | m!(z "hey");
  |     +
```

## Explanation

In Rust 2015 and 2018, `z"hey"` is two tokens: the identifier `z`
followed by the string literal `"hey"`. In Rust 2021, the `z` is
considered a prefix for `"hey"`.

This lint suggests to add whitespace between the `z` and `"hey"` tokens
to keep them separated in Rust 2021.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#rust-2021-prefixes-incompatible-syntax).
