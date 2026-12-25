# `unknown_lints`: a name in `[lints.cargo]` that Cargo does not know

- Group: `suspicious`
- Level: `warn`
- Minimal [`package.rust-version`](../the-manifest-format/rust-version/field-and-its-uses.md): `1.79.0`

## What it does

Checks for unknown lints in the `[lints.cargo]` table

## Why is this bad?

- The lint name could be misspelled, leading to confusion as to why it is
  not working as expected
- The unknown lint could end up causing an error if `cargo` decides to make
  a lint with the same name in the future

## Example

```toml
[lints.cargo]
this-lint-does-not-exist = "warn"
```

Source: [`lints`](https://doc.rust-lang.org/1.100.1/cargo/reference/lints.html#unknown_lints).
