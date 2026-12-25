# `clippy::mem_replace_with_default` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.42.0.

Message: replacing a value of type `T` with `T::default()` instead of using `std::mem::take`

## What it does

Checks for `std::mem::replace` on a value of type
`T` with `T::default()`.

## Why is this bad?

`std::mem` module already has the method `take` to
take the current value and replace it with the default value of that type.

## Example

```rust,no_run
let mut text = String::from("foo");
let replaced = std::mem::replace(&mut text, String::default());
```

Is better expressed with:

```rust,no_run
let mut text = String::from("foo");
let taken = std::mem::take(&mut text);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`mem_replace.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/mem_replace.rs#L69).
