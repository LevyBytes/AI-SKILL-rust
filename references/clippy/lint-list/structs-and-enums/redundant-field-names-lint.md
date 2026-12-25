# `clippy::redundant_field_names` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: checks for fields in struct literals where shorthands could be used

## What it does

Checks for fields in struct literals where shorthands
could be used.

## Why is this bad?

If the field and variable names are the same,
the field name is redundant.

## Example

```rust,no_run
let bar: u8 = 123;

struct Foo {
    bar: u8,
}

let foo = Foo { bar: bar };
```

the last line can be simplified to

```rust,ignore
let foo = Foo { bar };
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`redundant_field_names.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/redundant_field_names.rs#L8).
