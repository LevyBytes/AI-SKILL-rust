# `_mm_cmpistri`: index of a match in strings with implicit lengths, and its control modes

## `core::arch::x86::_mm_cmpistri`

```rust
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpistri(a: __m128i, b: __m128i, const IMM8: i32) -> i32
```

`core::arch::x86::_mm_cmpistri`, also `core::arch::x86_64::_mm_cmpistri`. Stable since 1.27.0.

Compares packed strings with implicit lengths in `a` and `b` using the
control in `IMM8` and return the generated index. Similar to
[`_mm_cmpestri`](cmpestri-its-control-modes-and-example.md) with the exception that [`_mm_cmpestri`](cmpestri-its-control-modes-and-example.md) requires the
lengths of `a` and `b` to be explicitly specified.

## Control modes

The control specified by `IMM8` may be one or more of the following.

### Data size and signedness

 - [`_SIDD_UBYTE_OPS`](../constants/sidd-string-compare-control.md) - Default
 - [`_SIDD_UWORD_OPS`](../constants/sidd-string-compare-control.md)
 - [`_SIDD_SBYTE_OPS`](../constants/sidd-string-compare-control.md)
 - [`_SIDD_SWORD_OPS`](../constants/sidd-string-compare-control.md)

### Comparison options

 - [`_SIDD_CMP_EQUAL_ANY`](../constants/sidd-string-compare-control.md) - Default
 - [`_SIDD_CMP_RANGES`](../constants/sidd-string-compare-control.md)
 - [`_SIDD_CMP_EQUAL_EACH`](../constants/sidd-string-compare-control.md)
 - [`_SIDD_CMP_EQUAL_ORDERED`](../constants/sidd-string-compare-control.md)

### Result polarity

 - [`_SIDD_POSITIVE_POLARITY`](../constants/sidd-string-compare-control.md) - Default
 - [`_SIDD_NEGATIVE_POLARITY`](../constants/sidd-string-compare-control.md)

### Bit returned

 - [`_SIDD_LEAST_SIGNIFICANT`](../constants/sidd-string-compare-control.md) - Default
 - [`_SIDD_MOST_SIGNIFICANT`](../constants/sidd-string-compare-control.md)

Source: [`sse42.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse42.rs#L264).
