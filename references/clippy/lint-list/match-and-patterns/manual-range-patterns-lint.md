# `clippy::manual_range_patterns` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.72.0.

Message: manually writing range patterns using a combined OR pattern (`|`)

## What it does

Looks for combined OR patterns that are all contained in a specific range,
e.g. `6 | 4 | 5 | 9 | 7 | 8` can be rewritten as `4..=9`.

## Why is this bad?

Using an explicit range is more concise and easier to read.

## Known issues

This lint intentionally does not handle numbers greater than `i128::MAX` for `u128` literals
in order to support negative numbers.

## Example

```rust,no_run
let x = 6;
let foo = matches!(x, 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10);
```

Use instead:

```rust,no_run
let x = 6;
let foo = matches!(x, 1..=10);
```

Source: [`manual_range_patterns.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_range_patterns.rs#L10).
