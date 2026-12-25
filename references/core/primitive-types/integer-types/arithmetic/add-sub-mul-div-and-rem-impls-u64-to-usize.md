# Unsigned integer types: `Add`, `Sub`, `Mul`, `Div`, `Rem` and their assigning forms, on `u64`, `u128` and `usize`

Written out for `u64`; `u128` and `usize` read their own names there. A line that names types limits what follows to them.

```rust
impl Div<NonZero<u64>> for u64
impl DivAssign<NonZero<u64>> for u64
impl DivAssign<u64> for Saturating<u64>
impl DivAssign<&u64> for Saturating<u64>
impl DivAssign<u64> for Wrapping<u64>
impl DivAssign<&u64> for Wrapping<u64>
impl Div for u64
impl Div<u64> for &u64
impl Div<&u64> for u64
impl Div<&u64> for &u64
impl DivAssign for u64
impl DivAssign<&u64> for u64
impl Rem<NonZero<u64>> for u64
impl RemAssign<NonZero<u64>> for u64
impl RemAssign<u64> for Saturating<u64>
impl RemAssign<&u64> for Saturating<u64>
impl RemAssign<u64> for Wrapping<u64>
impl RemAssign<&u64> for Wrapping<u64>
impl Rem for u64
impl Rem<u64> for &u64
impl Rem<&u64> for u64
impl Rem<&u64> for &u64
impl RemAssign for u64
impl RemAssign<&u64> for u64
impl AddAssign<u64> for Saturating<u64>
impl AddAssign<&u64> for Saturating<u64>
impl AddAssign<u64> for Wrapping<u64>
impl AddAssign<&u64> for Wrapping<u64>
impl Add for u64
impl Add<u64> for &u64
impl Add<&u64> for u64
impl Add<&u64> for &u64
impl AddAssign for u64
impl AddAssign<&u64> for u64
impl SubAssign<u64> for Saturating<u64>
impl SubAssign<&u64> for Saturating<u64>
impl SubAssign<u64> for Wrapping<u64>
impl SubAssign<&u64> for Wrapping<u64>
impl Sub for u64
impl Sub<u64> for &u64
impl Sub<&u64> for u64
impl Sub<&u64> for &u64
impl SubAssign for u64
impl SubAssign<&u64> for u64
impl MulAssign<u64> for Saturating<u64>
impl MulAssign<&u64> for Saturating<u64>
impl MulAssign<u64> for Wrapping<u64>
impl MulAssign<&u64> for Wrapping<u64>
impl Mul for u64
impl Mul<u64> for &u64
impl Mul<&u64> for u64
impl Mul<&u64> for &u64
impl MulAssign for u64
impl MulAssign<&u64> for u64
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1457).
