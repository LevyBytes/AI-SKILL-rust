# `std::num::FpCategory` enum

```rust
pub enum FpCategory {
    Nan,
    Infinite,
    Zero,
    Subnormal,
    Normal,
}
```

`std::num::FpCategory`, also `core::num::FpCategory`. Stable since 1.0.0.

A classification of floating point numbers.

This `enum` is used as the return type for [`f32::classify`](../primitive-types/float-types/classify.md#classify) and [`f64::classify`](../primitive-types/float-types/classify.md#classify). See
their documentation for more.

## Examples

```rust
use std::num::FpCategory;

let num = 12.4_f32;
let inf = f32::INFINITY;
let zero = 0f32;
let sub: f32 = 1.1754942e-38;
let nan = f32::NAN;

assert_eq!(num.classify(), FpCategory::Normal);
assert_eq!(inf.classify(), FpCategory::Infinite);
assert_eq!(zero.classify(), FpCategory::Zero);
assert_eq!(sub.classify(), FpCategory::Subnormal);
assert_eq!(nan.classify(), FpCategory::Nan);
```

## Variants

**`Nan`**: NaN (not a number): this value results from calculations like `(-1.0).sqrt()`.

See [the documentation for `f32`](../primitive-types/float-types/f32-type.md) for more information on the unusual properties
of NaN.

**`Infinite`**: Positive or negative infinity, which often results from dividing a nonzero number
by zero.

**`Zero`**: Positive or negative zero.

See [the documentation for `f32`](../primitive-types/float-types/f32-type.md) for more information on the signedness of zeroes.

**`Subnormal`**: “Subnormal” or “denormal” floating point representation (less precise, relative to
their magnitude, than `Normal`).

Subnormal numbers are larger in magnitude than `Zero` but smaller in magnitude than all
`Normal` numbers.

**`Normal`**: A regular floating point number, not any of the exceptional categories.

The smallest positive normal numbers are [`f32::MIN_POSITIVE`](../primitive-types/float-types/constants/min-and-min-positive.md#min_positive) and [`f64::MIN_POSITIVE`](../primitive-types/float-types/constants/min-and-min-positive.md#min_positive),
and the largest positive normal numbers are [`f32::MAX`](../primitive-types/float-types/constants/max.md#max) and [`f64::MAX`](../primitive-types/float-types/constants/max.md#max). (Unlike signed
integers, floating point numbers are symmetric in their range, so negating any of these
constants will produce their negative counterpart.)

## Trait implementations

```rust
impl Copy for FpCategory
impl Clone for FpCategory
impl StructuralPartialEq for FpCategory
impl PartialEq for FpCategory
impl Eq for FpCategory
impl Debug for FpCategory
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L1531).
