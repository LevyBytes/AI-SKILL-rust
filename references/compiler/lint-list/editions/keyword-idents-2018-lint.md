# `keyword_idents_2018` lint (allowed by default)

The `keyword_idents_2018` lint detects edition keywords being used as an
identifier.

## Example

```rust,edition2015,compile_fail
#![deny(keyword_idents_2018)]
// edition 2015
fn dyn() {}
```

This will produce:

```text
error: `dyn` is a keyword in the 2018 edition
 --> lint_example.rs:4:4
  |
4 | fn dyn() {}
  |    ^^^ help: you can use a raw identifier to stay compatible: `r#dyn`
  |
  = warning: this is accepted in the current edition (Rust 2015) but is a hard error in Rust 2018!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2018/new-keywords.html>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(keyword_idents_2018)]
  |         ^^^^^^^^^^^^^^^^^^^
```

## Explanation

Rust [editions](../../../editions/about-the-edition-guide.md) allow the language to evolve without breaking
backwards compatibility. This lint catches code that uses new keywords
that are added to the language that are used as identifiers (such as a
variable name, function name, etc.). If you switch the compiler to a
new edition without updating the code, then it will fail to compile if
you are using a new keyword as an identifier.

You can manually change the identifiers to a non-keyword, or use a
[raw identifier](../../../language/lexical-structure/identifiers.md), for example `r#dyn`, to transition to a new edition.

This lint solves the problem automatically. It is "allow" by default
because the code is perfectly valid in older editions. The [`cargo fix`](../../../cargo/cargo-commands/build-commands/cargo-fix/cargo-fix-description.md) tool with the `--edition` flag will switch this lint to "warn"
and automatically apply the suggested fix from the compiler (which is
to use a raw identifier). This provides a completely automated way to
update old code for a new edition.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#keyword-idents-2018).
