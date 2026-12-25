# `clippy::manual_range_contains` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.49.0.

Message: manually reimplementing {`Range`, `RangeInclusive`}`::contains`

## What it does

Checks for expressions like `x >= 3 && x < 8` that could
be more readably expressed as `(3..8).contains(&x)`.

## Why is this bad?

`contains` expresses the intent better and has less
failure modes (such as fencepost errors or using `||` instead of `&&`).

## Example

```rust,no_run
// given
let x = 6;

assert!(x >= 3 && x < 8);
```

Use instead:

```rust,no_run
# let x = 6;
assert!((3..8).contains(&x));
```

## Limitations

Out-of-range checks on floating-point types, such as `q < 0.0 || q > 1.0`,
are not linted. For `NaN`, that expression is `false`, but
`!(0.0..=1.0).contains(&q)` is `true`, so the suggested rewrite would
change control flow.

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`ranges.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ranges.rs#L22).
