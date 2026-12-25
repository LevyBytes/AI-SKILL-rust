# Traits implemented by `bool`: bitwise operators, conversion, comparison and formatting

## Operator traits

```rust
impl Not for bool
impl Not for &bool
impl BitAnd for bool
impl BitAnd<bool> for &bool
impl BitAnd<&bool> for bool
impl BitAnd<&bool> for &bool
impl BitOr for bool
impl BitOr<bool> for &bool
impl BitOr<&bool> for bool
impl BitOr<&bool> for &bool
impl BitXor for bool
impl BitXor<bool> for &bool
impl BitXor<&bool> for bool
impl BitXor<&bool> for &bool
impl BitAndAssign for bool
impl BitAndAssign<&bool> for bool
impl BitOrAssign for bool
impl BitOrAssign<&bool> for bool
impl BitXorAssign for bool
impl BitXorAssign<&bool> for bool
impl<T, const N: usize> BitAnd<bool> for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitAnd<Mask<T, N>> for bool where T: MaskElement
impl<T, const N: usize> BitOr<bool> for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitOr<Mask<T, N>> for bool where T: MaskElement
impl<T, const N: usize> BitXor<bool> for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitXor<Mask<T, N>> for bool where T: MaskElement
impl<T, const N: usize> BitAndAssign<bool> for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitOrAssign<bool> for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitXorAssign<bool> for Mask<T, N> where T: MaskElement
```

## Conversion traits

```rust
impl From<bool> for u8
impl From<bool> for u16
impl From<bool> for u32
impl From<bool> for u64
impl From<bool> for u128
impl From<bool> for usize
impl From<bool> for i8
impl From<bool> for i16
impl From<bool> for i32
impl From<bool> for i64
impl From<bool> for i128
impl From<bool> for isize
impl From<bool> for f16
impl From<bool> for f32
impl From<bool> for f64
impl From<bool> for f128
impl TryFrom<u128> for bool
impl TryFrom<u64> for bool
impl TryFrom<u32> for bool
impl TryFrom<u16> for bool
impl TryFrom<u8> for bool
impl TryFrom<i128> for bool
impl TryFrom<i64> for bool
impl TryFrom<i32> for bool
impl TryFrom<i16> for bool
impl TryFrom<i8> for bool
impl From<bool> for AtomicBool
impl FromStr for bool
```

## Comparison, cloning, hashing and marker traits

```rust
impl UseCloned for bool
impl Clone for bool
impl PartialEq for bool
impl Eq for bool
impl PartialOrd for bool
impl Ord for bool
impl Default for bool
impl StructuralPartialEq for bool
impl Copy for bool
impl ConstParamTy_ for bool
impl Hash for bool
```

## Formatting and error traits

```rust
impl Debug for bool
impl Display for bool
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L61).
