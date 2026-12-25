# Float types: comparison, cloning and marker traits

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## Comparison, cloning, hashing and marker traits

```rust
impl UseCloned for f64
impl Clone for f64
impl ClampBounds<f64> for RangeFrom<f64>
impl ClampBounds<f64> for RangeToInclusive<f64>
impl ClampBounds<f64> for RangeInclusive<f64>
impl PartialEq for f64
impl PartialOrd for f64
impl Default for f64
impl Copy for f64
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1141).
