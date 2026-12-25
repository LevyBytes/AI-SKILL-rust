# `clippy::eq_op` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: equal operands on both sides of a comparison or bitwise combination (e.g., `x == x`)

## What it does

Checks for equal operands to comparison, logical and
bitwise, difference and division binary operators (`==`, `>`, etc., `&&`,
`||`, `&`, `|`, `^`, `-` and `/`).

## Why is this bad?

This is usually just a typo or a copy and paste error.

## Known problems

False negatives: We had some false positives regarding
calls (notably [racer](https://github.com/phildawes/racer) had one instance
of `x.pop() && x.pop()`), so we removed matching any function or method
calls. We may introduce a list of known pure functions in the future.

## Example

```rust,no_run
# let x = 1;
if x + 1 == x + 1 {}

// or

# let a = 3;
# let b = 4;
assert_eq!(a, a);
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L288).
