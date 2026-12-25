# Unsigned integer types: `Add`, `Sub`, `Mul`, `Div`, `Rem` and their assigning forms, on `u32`

```rust
impl Div<NonZero<u32>> for u32
impl DivAssign<NonZero<u32>> for u32
impl DivAssign<u32> for Saturating<u32>
impl DivAssign<&u32> for Saturating<u32>
impl DivAssign<u32> for Wrapping<u32>
impl DivAssign<&u32> for Wrapping<u32>
impl Div for u32
impl Div<u32> for &u32
impl Div<&u32> for u32
impl Div<&u32> for &u32
impl DivAssign for u32
impl DivAssign<&u32> for u32
impl Div<u32> for Duration
impl DivAssign<u32> for Duration
impl Rem<NonZero<u32>> for u32
impl RemAssign<NonZero<u32>> for u32
impl RemAssign<u32> for Saturating<u32>
impl RemAssign<&u32> for Saturating<u32>
impl RemAssign<u32> for Wrapping<u32>
impl RemAssign<&u32> for Wrapping<u32>
impl Rem for u32
impl Rem<u32> for &u32
impl Rem<&u32> for u32
impl Rem<&u32> for &u32
impl RemAssign for u32
impl RemAssign<&u32> for u32
impl AddAssign<u32> for Saturating<u32>
impl AddAssign<&u32> for Saturating<u32>
impl AddAssign<u32> for Wrapping<u32>
impl AddAssign<&u32> for Wrapping<u32>
impl Add for u32
impl Add<u32> for &u32
impl Add<&u32> for u32
impl Add<&u32> for &u32
impl AddAssign for u32
impl AddAssign<&u32> for u32
impl SubAssign<u32> for Saturating<u32>
impl SubAssign<&u32> for Saturating<u32>
impl SubAssign<u32> for Wrapping<u32>
impl SubAssign<&u32> for Wrapping<u32>
impl Sub for u32
impl Sub<u32> for &u32
impl Sub<&u32> for u32
impl Sub<&u32> for &u32
impl SubAssign for u32
impl SubAssign<&u32> for u32
impl MulAssign<u32> for Saturating<u32>
impl MulAssign<&u32> for Saturating<u32>
impl MulAssign<u32> for Wrapping<u32>
impl MulAssign<&u32> for Wrapping<u32>
impl Mul for u32
impl Mul<u32> for &u32
impl Mul<&u32> for u32
impl Mul<&u32> for &u32
impl MulAssign for u32
impl MulAssign<&u32> for u32
impl Mul<u32> for Duration
impl Mul<Duration> for u32
impl MulAssign<u32> for Duration
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1451).
