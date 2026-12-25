# `clippy::large_digit_groups` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: grouping digits into groups that are too large

## What it does

Warns if the digits of an integral or floating-point
constant are grouped into groups that
are too large.

## Why is this bad?

Negatively impacts readability.

## Example

```rust,no_run
let x: u64 = 6186491_8973511;
```

Source: [`literal_representation.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/literal_representation.rs#L60).
