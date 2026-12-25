# `clippy::double_comparisons` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: unnecessary double comparisons that can be simplified

## What it does

Checks for double comparisons that could be simplified to a single expression.

## Why is this bad?

Readability.

## Example

```rust,no_run
# let x = 1;
# let y = 2;
if x == y || x < y {}
```

Use instead:

```rust,no_run
# let x = 1;
# let y = 2;
if x <= y {}
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L230).
