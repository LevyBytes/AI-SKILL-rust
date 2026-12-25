# `clippy::manual_let_else` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.67.0.

Message: manual implementation of a let...else statement

## What it does

Warn of cases where `let...else` could be used

## Why is this bad?

`let...else` provides a standard construct for this pattern
that people can easily recognize. It's also more compact.

## Example

```rust,no_run
# let w = Some(0);
let v = if let Some(v) = w { v } else { return };
```

Could be written:

```rust,no_run
# fn main () {
# let w = Some(0);
let Some(v) = w else { return };
# }
```

## Configuration

- [`matches-for-let-else`](../../configuration/lint-configuration/code-style/initialization-and-let-else-options.md#matches-for-let-else): Whether the matches should be considered by the lint, and whether there should be filtering for common types. (default: `"WellKnownTypes"`)
- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_let_else.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_let_else.rs#L20).
