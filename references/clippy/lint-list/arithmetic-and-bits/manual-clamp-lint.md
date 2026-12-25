# `clippy::manual_clamp` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.66.0.

Message: using a clamp pattern instead of the clamp function

## What it does

Identifies good opportunities for a clamp function from std or core, and suggests using it.

## Why is this bad?

clamp is much shorter, easier to read, and doesn't use any control flow.

## Limitations

This lint will only trigger if max and min are known at compile time, and max is
greater than min.

## Known issue(s)

If the clamped variable is NaN this suggestion will cause the code to propagate NaN
rather than returning either `max` or `min`.

`clamp` functions will panic if `max < min`, `max.is_nan()`, or `min.is_nan()`.
Some may consider panicking in these situations to be desirable, but it also may
introduce panicking where there wasn't any before.

See also [the discussion in the
PR](https://github.com/rust-lang/rust-clippy/pull/9484#issuecomment-1278922613).

## Examples

```rust,no_run
# let (input, min, max) = (0, -2, 1);
if input > max {
    max
} else if input < min {
    min
} else {
    input
}
# ;
```

```rust,no_run
# let (input, min, max) = (0, -2, 1);
input.max(min).min(max)
# ;
```

```rust,no_run
# let (input, min, max) = (0, -2, 1);
match input {
    x if x > max => max,
    x if x < min => min,
    x => x,
}
# ;
```

```rust,no_run
# let (input, min, max) = (0, -2, 1);
let mut x = input;
if x < min { x = min; }
if x > max { x = max; }
```

Use instead:

```rust,no_run
# let (input, min, max) = (0, -2, 1);
input.clamp(min, max)
# ;
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_clamp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_clamp.rs#L21).
