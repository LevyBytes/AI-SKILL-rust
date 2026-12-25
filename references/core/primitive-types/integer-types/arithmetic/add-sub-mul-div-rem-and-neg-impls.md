# Signed integer types: `Neg`, `Add`, `Sub`, `Mul`, `Div`, `Rem` and their assigning forms

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

```rust
impl AddAssign<i64> for Saturating<i64>
impl AddAssign<&i64> for Saturating<i64>
impl AddAssign<i64> for Wrapping<i64>
impl AddAssign<&i64> for Wrapping<i64>
impl Add for i64
impl Add<i64> for &i64
impl Add<&i64> for i64
impl Add<&i64> for &i64
impl AddAssign for i64
impl AddAssign<&i64> for i64
impl SubAssign<i64> for Saturating<i64>
impl SubAssign<&i64> for Saturating<i64>
impl SubAssign<i64> for Wrapping<i64>
impl SubAssign<&i64> for Wrapping<i64>
impl Sub for i64
impl Sub<i64> for &i64
impl Sub<&i64> for i64
impl Sub<&i64> for &i64
impl SubAssign for i64
impl SubAssign<&i64> for i64
impl MulAssign<i64> for Saturating<i64>
impl MulAssign<&i64> for Saturating<i64>
impl MulAssign<i64> for Wrapping<i64>
impl MulAssign<&i64> for Wrapping<i64>
impl Mul for i64
impl Mul<i64> for &i64
impl Mul<&i64> for i64
impl Mul<&i64> for &i64
impl MulAssign for i64
impl MulAssign<&i64> for i64
impl DivAssign<i64> for Saturating<i64>
impl DivAssign<&i64> for Saturating<i64>
impl DivAssign<i64> for Wrapping<i64>
impl DivAssign<&i64> for Wrapping<i64>
impl Div for i64
impl Div<i64> for &i64
impl Div<&i64> for i64
impl Div<&i64> for &i64
impl DivAssign for i64
impl DivAssign<&i64> for i64
impl RemAssign<i64> for Saturating<i64>
impl RemAssign<&i64> for Saturating<i64>
impl RemAssign<i64> for Wrapping<i64>
impl RemAssign<&i64> for Wrapping<i64>
impl Rem for i64
impl Rem<i64> for &i64
impl Rem<&i64> for i64
impl Rem<&i64> for &i64
impl RemAssign for i64
impl RemAssign<&i64> for i64
impl Neg for i64
impl Neg for &i64
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1397).
