# `rust_2024_guarded_string_incompatible_syntax` lint (allowed by default)

The `rust_2024_guarded_string_incompatible_syntax` lint detects `#` tokens
that will be parsed as part of a guarded string literal in Rust 2024.

## Example

```rust,edition2021,compile_fail
#![deny(rust_2024_guarded_string_incompatible_syntax)]

macro_rules! m {
    (# $x:expr #) => ();
    (# $x:expr) => ();
}

m!(#"hey"#);
m!(#"hello");
```

This will produce:

```text
error: this is parsed as a guarded string literal in Rust 2024 and onward
 --> lint_example.rs:9:4
  |
9 | m!(#"hey"#);
  |    ^^^^^^^
  |
  = warning: this is accepted in the current edition (Rust 2021) but is a hard error in Rust 2024!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/reserved-syntax.html>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(rust_2024_guarded_string_incompatible_syntax)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: consider inserting whitespace here to avoid this
  |
9 | m!(# "hey"#);
  |     +


error: this is parsed as a guarded string literal in Rust 2024 and onward
  --> lint_example.rs:10:4
   |
10 | m!(#"hello");
   |    ^^^^^^^^
   |
   = warning: this is accepted in the current edition (Rust 2021) but is a hard error in Rust 2024!
   = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/reserved-syntax.html>
help: consider inserting whitespace here to avoid this
   |
10 | m!(# "hello");
   |     +
```

## Explanation

Prior to Rust 2024, `#"hey"#` is three tokens: the first `#`
followed by the string literal `"hey"` then the final `#`.
In Rust 2024, the whole sequence is considered a single token.

This lint suggests to add whitespace between the leading `#`
and the string to keep them separated in Rust 2024.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#rust-2024-guarded-string-incompatible-syntax).
