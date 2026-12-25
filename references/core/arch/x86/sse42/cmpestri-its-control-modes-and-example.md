# `_mm_cmpestri`: index of a match in strings with explicit lengths, its control modes and an example

## `core::arch::x86::_mm_cmpestri`

```rust
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpestri(a: __m128i, la: i32, b: __m128i, lb: i32, const IMM8: i32) -> i32
```

`core::arch::x86::_mm_cmpestri`, also `core::arch::x86_64::_mm_cmpestri`. Stable since 1.27.0.

Compares packed strings `a` and `b` with lengths `la` and `lb` using the
control in `IMM8` and return the generated index. Similar to
[`_mm_cmpistri`](cmpistri-and-its-control-modes.md) with the exception that [`_mm_cmpistri`](cmpistri-and-its-control-modes.md) implicitly
determines the length of `a` and `b`.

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

## Examples

```rust
#[cfg(target_arch = "x86")]
use std::arch::x86::*;
#[cfg(target_arch = "x86_64")]
use std::arch::x86_64::*;

# fn main() {
#     if is_x86_feature_detected!("sse4.2") {
#         #[target_feature(enable = "sse4.2")]
#         unsafe fn worker() {

// The string we want to find a substring in
let haystack = b"Split \r\n\t line  ";

// The string we want to search for with some
// extra bytes we do not want to search for.
let needle = b"\r\n\t ignore this ";

let a = unsafe { _mm_loadu_si128(needle.as_ptr() as *const _) };
let b = unsafe { _mm_loadu_si128(haystack.as_ptr() as *const _) };

// Note: We explicitly specify we only want to search `b` for the
// first 3 characters of a.
let idx = _mm_cmpestri(a, 3, b, 15, _SIDD_CMP_EQUAL_ORDERED);

assert_eq!(idx, 6);
#         }
#         unsafe { worker(); }
#     }
# }
```

[Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpestri)

Source: [`sse42.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse42.rs#L441).
