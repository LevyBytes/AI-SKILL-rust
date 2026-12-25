# `clippy::nonstandard_macro_braces` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.55.0.

Message: check consistent use of braces in macro

## What it does

Checks that common macros are used with consistent bracing.

## Why is this bad?

Having non-conventional braces on well-stablished macros can be confusing
when debugging, and they bring incosistencies with the rest of the ecosystem.

## Example

```rust,no_run
vec!{1, 2, 3};
```

Use instead:

```rust,no_run
vec![1, 2, 3];
```

## Configuration

- [`standard-macro-braces`](../../configuration/lint-configuration/code-style/format-raw-string-and-macro-brace-options.md#standard-macro-braces): Enforce the named macros always use the braces specified. (default: `[]`)

Source: [`nonstandard_macro_braces.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/nonstandard_macro_braces.rs#L15).
