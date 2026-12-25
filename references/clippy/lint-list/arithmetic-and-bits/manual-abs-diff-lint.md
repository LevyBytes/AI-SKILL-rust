# `clippy::manual_abs_diff` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.88.0.

Message: using an if-else pattern instead of `abs_diff`

## What it does

Detects patterns like `if a > b { a - b } else { b - a }` and suggests using `a.abs_diff(b)`.

## Why is this bad?

Using `abs_diff` is shorter, more readable, and avoids control flow.

## Examples

```rust,no_run
# let (a, b) = (5_usize, 3_usize);
if a > b {
    a - b
} else {
    b - a
}
# ;
```

Use instead:

```rust,no_run
# let (a, b) = (5_usize, 3_usize);
a.abs_diff(b)
# ;
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_abs_diff.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_abs_diff.rs#L14).
