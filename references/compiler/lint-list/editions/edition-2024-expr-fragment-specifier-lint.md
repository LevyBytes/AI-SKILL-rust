# `edition_2024_expr_fragment_specifier` lint (allowed by default)

The `edition_2024_expr_fragment_specifier` lint detects the use of
`expr` fragments in macros during migration to the 2024 edition.

The `expr` fragment specifier will accept more expressions in the 2024
edition. To maintain the behavior from the 2021 edition and earlier, use
the `expr_2021` fragment specifier.

## Example

```rust,edition2021,compile_fail
#![deny(edition_2024_expr_fragment_specifier)]
macro_rules! m {
  ($e:expr) => {
      $e
  }
}

fn main() {
   m!(1);
}
```

This will produce:

```text
error: the `expr` fragment specifier will accept more expressions in the 2024 edition
 --> lint_example.rs:3:7
  |
3 |   ($e:expr) => {
  |       ^^^^
  |
  = warning: this changes meaning in Rust 2024
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/macro-fragment-specifiers.html>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(edition_2024_expr_fragment_specifier)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: to keep the existing behavior, use the `expr_2021` fragment specifier
  |
3 |   ($e:expr_2021) => {
  |           +++++
```

## Explanation

Rust [editions](../../../editions/about-the-edition-guide.md) allow the language to evolve without breaking backwards
compatibility. This lint catches code that uses [macro matcher fragment
specifiers](../../../editions/rust-2024/language/macro-fragment-specifiers.md) that have changed meaning in the 2024 edition. If you switch
to the new edition without updating the code, your macros may behave
differently.

In the 2024 edition, the `expr` fragment specifier `expr` will also
match `const { ... }` blocks. This means if a macro had a pattern that
matched `$e:expr` and another that matches `const { $e: expr }`, for
example, that under the 2024 edition the first pattern would match while
in the 2021 and earlier editions the second pattern would match. To keep
the old behavior, use the `expr_2021` fragment specifier.

This lint detects macros whose behavior might change due to the changing
meaning of the `expr` fragment specifier. It is "allow" by default
because the code is perfectly valid in older editions. The [`cargo fix`](../../../cargo/cargo-commands/build-commands/cargo-fix/cargo-fix-description.md)
tool with the `--edition` flag will switch this lint to "warn" and
automatically apply the suggested fix from the compiler. This provides a
completely automated way to update old code for a new edition.

Using `cargo fix --edition` with this lint will ensure that your code
retains the same behavior. This may not be the desired, as macro authors
often will want their macros to use the latest grammar for matching
expressions. Be sure to carefully review changes introduced by this lint
to ensure the macros implement the desired behavior.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#edition-2024-expr-fragment-specifier).
