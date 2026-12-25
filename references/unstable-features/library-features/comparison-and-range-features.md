# Unstable library features: comparison, clamping and ranges

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `bound_as_ref` | `Bound::as_mut` | [#80996](https://github.com/rust-lang/rust/issues/80996) |
| `bound_copied` | `Bound::copied` | [#145966](https://github.com/rust-lang/rust/issues/145966) |
| `clamp_bounds` | `RangeFrom::clamp`, `RangeInclusive::clamp`, `ClampBounds::clamp` and 3 more | [#147781](https://github.com/rust-lang/rust/issues/147781) |
| `clamp_magnitude` | `f32::clamp_magnitude`, `f64::clamp_magnitude`, `i8::clamp_magnitude` and 7 more | [#148519](https://github.com/rust-lang/rust/issues/148519) |
| `clamp_to` | `f16::clamp_to`, `f128::clamp_to`, `f32::clamp_to` and 2 more | [#147781](https://github.com/rust-lang/rust/issues/147781) |
| `cmp_minmax` | `cmp::minmax_by_key`, `cmp::minmax`, `cmp::minmax_by` | [#115939](https://github.com/rust-lang/rust/issues/115939) |
| `cmp_splat` | `cmp::largest`, `cmp::smallest` | [#160728](https://github.com/rust-lang/rust/issues/160728) |
| `cmp_splat_internals` | no public item | [#160728](https://github.com/rust-lang/rust/issues/160728) |
| `const_cmp` | no public item | [#143800](https://github.com/rust-lang/rust/issues/143800) |
| `const_range` | no public item | none |
| `const_range_bounds` | no public item | [#108082](https://github.com/rust-lang/rust/issues/108082) |
| `derive_eq_internals` | no public item | none |
| `new_range_remainder` | `RangeInclusiveIter::remainder`, `RangeIter::remainder`, `RangeFromIter::remainder` | [#154458](https://github.com/rust-lang/rust/issues/154458) |
| `one_sided_range` | `RangeTo::bound`, `OneSidedRange::bound`, `ops::range::OneSidedRange` and 3 more | [#69780](https://github.com/rust-lang/rust/issues/69780) |
| `partial_ord_chaining_methods` | no public item | none |
| `range_bounds_is_empty` | `RangeBounds::is_empty` | [#137300](https://github.com/rust-lang/rust/issues/137300) |
| `range_into_bounds` | `(Bound::into_bounds`, `RangeTo::into_bounds`, `RangeInclusive::into_bounds` and 7 more | [#136903](https://github.com/rust-lang/rust/issues/136903) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
