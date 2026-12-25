# Float types: operator traits

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## Operator traits

```rust
impl Add for f64
impl Add<f64> for &f64
impl Add<&f64> for f64
impl Add<&f64> for &f64
impl Sub for f64
impl Sub<f64> for &f64
impl Sub<&f64> for f64
impl Sub<&f64> for &f64
impl Mul for f64
impl Mul<f64> for &f64
impl Mul<&f64> for f64
impl Mul<&f64> for &f64
impl Div for f64
impl Div<f64> for &f64
impl Div<&f64> for f64
impl Div<&f64> for &f64
impl Rem for f64
impl Rem<f64> for &f64
impl Rem<&f64> for f64
impl Rem<&f64> for &f64
impl Neg for f64
impl Neg for &f64
impl AddAssign for f64
impl AddAssign<&f64> for f64
impl SubAssign for f64
impl SubAssign<&f64> for f64
impl MulAssign for f64
impl MulAssign<&f64> for f64
impl DivAssign for f64
impl DivAssign<&f64> for f64
impl RemAssign for f64
impl RemAssign<&f64> for f64
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1141).
