# `clippy::range_minus_one` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: `x..=(y-1)` reads better as `x..y`

## What it does

Checks for inclusive ranges where 1 is subtracted from
the upper bound, e.g., `x..=(y-1)`.

## Why is this bad?

The code is more readable with an exclusive range
like `x..y`.

## Limitations

The lint is conservative and will trigger only when switching
from an inclusive to an exclusive range is provably safe from
a typing point of view. This corresponds to situations where
the range is used as an iterator, or for indexing.

## Example

```rust,no_run
# let x = 0;
# let y = 1;
for i in x..=(y-1) {
    // ..
}
```

Use instead:

```rust,no_run
# let x = 0;
# let y = 1;
for i in x..y {
    // ..
}
```

Source: [`ranges.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ranges.rs#L55).
