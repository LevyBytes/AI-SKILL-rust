# Unsigned integer types: `Add`, `Sub`, `Mul`, `Div`, `Rem` and their assigning forms, on `u8` and `u16`

Written out for `u8`; `u16` reads its own name there. A line that names types limits what follows to them.

```rust
impl Div<NonZero<u8>> for u8
impl DivAssign<NonZero<u8>> for u8
impl DivAssign<u8> for Saturating<u8>
impl DivAssign<&u8> for Saturating<u8>
impl DivAssign<u8> for Wrapping<u8>
impl DivAssign<&u8> for Wrapping<u8>
impl Div for u8
impl Div<u8> for &u8
impl Div<&u8> for u8
impl Div<&u8> for &u8
impl DivAssign for u8
impl DivAssign<&u8> for u8
impl Rem<NonZero<u8>> for u8
impl RemAssign<NonZero<u8>> for u8
impl RemAssign<u8> for Saturating<u8>
impl RemAssign<&u8> for Saturating<u8>
impl RemAssign<u8> for Wrapping<u8>
impl RemAssign<&u8> for Wrapping<u8>
impl Rem for u8
impl Rem<u8> for &u8
impl Rem<&u8> for u8
impl Rem<&u8> for &u8
impl RemAssign for u8
impl RemAssign<&u8> for u8
impl AddAssign<u8> for Saturating<u8>
impl AddAssign<&u8> for Saturating<u8>
impl AddAssign<u8> for Wrapping<u8>
impl AddAssign<&u8> for Wrapping<u8>
impl Add for u8
impl Add<u8> for &u8
impl Add<&u8> for u8
impl Add<&u8> for &u8
impl AddAssign for u8
impl AddAssign<&u8> for u8
impl SubAssign<u8> for Saturating<u8>
impl SubAssign<&u8> for Saturating<u8>
impl SubAssign<u8> for Wrapping<u8>
impl SubAssign<&u8> for Wrapping<u8>
impl Sub for u8
impl Sub<u8> for &u8
impl Sub<&u8> for u8
impl Sub<&u8> for &u8
impl SubAssign for u8
impl SubAssign<&u8> for u8
impl MulAssign<u8> for Saturating<u8>
impl MulAssign<&u8> for Saturating<u8>
impl MulAssign<u8> for Wrapping<u8>
impl MulAssign<&u8> for Wrapping<u8>
impl Mul for u8
impl Mul<u8> for &u8
impl Mul<&u8> for u8
impl Mul<&u8> for &u8
impl MulAssign for u8
impl MulAssign<&u8> for u8
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1439).
