# `clippy::blanket_clippy_restriction_lints` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.47.0.

Message: enabling the complete restriction group

## What it does

Checks for `warn`/`deny`/`forbid` attributes targeting the whole clippy::restriction category.

## Why is this bad?

Restriction lints sometimes are in contrast with other lints or even go against idiomatic rust.
These lints should only be enabled on a lint-by-lint basis and with careful consideration.

## Example

```rust,no_run
#![deny(clippy::restriction)]
```

Use instead:

```rust,no_run
#![deny(clippy::as_conversions)]
```

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L84).
