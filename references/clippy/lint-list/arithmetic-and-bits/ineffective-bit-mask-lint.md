# `clippy::ineffective_bit_mask` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: expressions where a bit mask will be rendered useless by a comparison, e.g., `(x | 1) > 2`

## What it does

Checks for bit masks in comparisons which can be removed
without changing the outcome. The basic structure can be seen in the
following table:

|Comparison| Bit Op   |Example     |equals |
|----------|----------|------------|-------|
|`>` / `<=`|`\|` / `^`|`x \| 2 > 3`|`x > 3`|
|`<` / `>=`|`\|` / `^`|`x ^ 1 < 4` |`x < 4`|

## Why is this bad?

Not equally evil as [`bad_bit_mask`](bad-bit-mask-lint.md),
but still a bit misleading, because the bit mask is ineffective.

## Known problems

False negatives: This lint will only match instances
where we have figured out the math (which is for a power-of-two compared
value). This means things like `x | 1 >= 7` (which would be better written
as `x >= 6`) will not be reported (but bit masks like this are fairly
uncommon).

## Example

```rust,no_run
# let x = 1;
if (x | 1 > 3) {  }
```

Use instead:

```rust,no_run
# let x = 1;
if (x >= 2) {  }
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L558).
