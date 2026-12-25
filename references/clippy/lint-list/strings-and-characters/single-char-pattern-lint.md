# `clippy::single_char_pattern` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: using a single-character str where a char could be used, e.g., `_.split("x")`

## What it does

Checks for string methods that receive a single-character
`str` as an argument, e.g., `_.split("x")`.

## Why is this bad?

While this can make a perf difference on some systems,
benchmarks have proven inconclusive. But at least using a
char literal makes it clear that we are looking at a single
character.

## Known problems

Does not catch multi-byte unicode characters. This is by
design, on many machines, splitting by a non-ascii char is
actually slower. Please do your own measurements instead of
relying solely on the results of this lint.

## Example

```rust,ignore
_.split("x");
```

Use instead:

```rust,ignore
_.split('x');
```

Source: [`string_patterns.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/string_patterns.rs#L42).
