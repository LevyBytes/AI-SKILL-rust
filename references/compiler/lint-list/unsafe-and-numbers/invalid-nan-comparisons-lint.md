# `invalid_nan_comparisons` lint (warn by default)

The `invalid_nan_comparisons` lint checks comparison with `f32::NAN` or `f64::NAN`
as one of the operand.

## Example

```rust
let a = 2.3f32;
if a == f32::NAN {}
```

This will produce:

```text
warning: incorrect NaN comparison, NaN cannot be directly compared to itself
 --> lint_example.rs:3:4
  |
3 | if a == f32::NAN {}
  |    ^^^^^^^^^^^^^
  |
  = note: `#[warn(invalid_nan_comparisons)]` on by default
help: use `f32::is_nan()` or `f64::is_nan()` instead
  |
3 - if a == f32::NAN {}
3 + if a.is_nan() {}
  |
```

## Explanation

NaN does not compare meaningfully to anything – not
even itself – so those comparisons are always false.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#invalid-nan-comparisons).
