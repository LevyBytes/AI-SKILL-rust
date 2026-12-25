# `clippy::bool_comparison` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: comparing a variable to a boolean, e.g., `if x == true` or `if x != true`

## What it does

Checks for expressions of the form `x == true`,
`x != true` and order comparisons such as `x < true` (or vice versa) and
suggest using the variable directly.

## Why is this bad?

Unnecessary code.

## Example

```rust,ignore
if x == true {}
if y == false {}
```

use `x` directly:

```rust,ignore
if x {}
if !y {}
```

Source: [`bool_comparison.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/bool_comparison.rs#L10).
