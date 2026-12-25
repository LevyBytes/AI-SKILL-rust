# `clippy::module_inception` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: modules that have the same name as their parent module

## What it does

Checks for modules that have the same name as their
parent module

## Why is this bad?

A typical beginner mistake is to have `mod foo;` and
again `mod foo { .. }` in `foo.rs`.
The expectation is that items inside the inner `mod foo { .. }` are then
available
through `foo::x`, but they are only available through
`foo::foo::x`.
If this is done on purpose, it would be better to choose a more
representative module name.

## Example

```rust,ignore
// lib.rs
mod foo;
// foo.rs
mod foo {
    ...
}
```

## Configuration

- [`allow-private-module-inception`](../../configuration/lint-configuration/naming/repeated-prefixes-in-names.md#allow-private-module-inception): Whether to allow module inception if it's not public. (default: `false`)

Source: [`item_name_repetitions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/item_name_repetitions.rs#L47).
