# `NonZero`: `BitOr`, `Neg`, division, comparison, marker and formatting impls

## Operator traits

```rust
impl<T> BitOr for NonZero<T> where T: ZeroablePrimitive + BitOr<Output = T>
impl<T> BitOr<T> for NonZero<T> where T: ZeroablePrimitive + BitOr<Output = T>
impl<T> BitOrAssign for NonZero<T> where T: ZeroablePrimitive, Self: BitOr<Output = Self>
impl<T> BitOrAssign<T> for NonZero<T> where T: ZeroablePrimitive, Self: BitOr<T, Output = Self>
impl Div<NonZero<u8>> for u8
impl DivAssign<NonZero<u8>> for u8
impl Rem<NonZero<u8>> for u8
impl RemAssign<NonZero<u8>> for u8
impl Div<NonZero<u16>> for u16
impl DivAssign<NonZero<u16>> for u16
impl Rem<NonZero<u16>> for u16
impl RemAssign<NonZero<u16>> for u16
impl Div<NonZero<u32>> for u32
impl DivAssign<NonZero<u32>> for u32
impl Rem<NonZero<u32>> for u32
impl RemAssign<NonZero<u32>> for u32
impl Div<NonZero<u64>> for u64
impl DivAssign<NonZero<u64>> for u64
impl Rem<NonZero<u64>> for u64
impl RemAssign<NonZero<u64>> for u64
impl Div<NonZero<u128>> for u128
impl DivAssign<NonZero<u128>> for u128
impl Rem<NonZero<u128>> for u128
impl RemAssign<NonZero<u128>> for u128
impl Div<NonZero<usize>> for usize
impl DivAssign<NonZero<usize>> for usize
impl Rem<NonZero<usize>> for usize
impl RemAssign<NonZero<usize>> for usize
impl Neg for NonZero<i8>
impl Neg for &NonZero<i8>
impl Neg for NonZero<i16>
impl Neg for &NonZero<i16>
impl Neg for NonZero<i32>
impl Neg for &NonZero<i32>
impl Neg for NonZero<i64>
impl Neg for &NonZero<i64>
impl Neg for NonZero<i128>
impl Neg for &NonZero<i128>
impl Neg for NonZero<isize>
impl Neg for &NonZero<isize>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T> Freeze for NonZero<T> where T: ZeroablePrimitive + Freeze
impl<T> Send for NonZero<T> where T: ZeroablePrimitive + Send
impl<T> Sync for NonZero<T> where T: ZeroablePrimitive + Sync
impl<T> Unpin for NonZero<T> where T: ZeroablePrimitive + Unpin
impl<T> Clone for NonZero<T> where T: ZeroablePrimitive
impl<T> UseCloned for NonZero<T> where T: ZeroablePrimitive
impl<T> Copy for NonZero<T> where T: ZeroablePrimitive
impl<T> PartialEq for NonZero<T> where T: ZeroablePrimitive + PartialEq
impl<T> StructuralPartialEq for NonZero<T> where T: ZeroablePrimitive + StructuralPartialEq
impl<T> Eq for NonZero<T> where T: ZeroablePrimitive + Eq
impl<T> PartialOrd for NonZero<T> where T: ZeroablePrimitive + PartialOrd
impl<T> Ord for NonZero<T> where T: ZeroablePrimitive + Ord
impl<T> Hash for NonZero<T> where T: ZeroablePrimitive + Hash
```

## Formatting and error traits

```rust
impl<T> Debug for NonZero<T> where T: ZeroablePrimitive + Debug
impl<T> Display for NonZero<T> where T: ZeroablePrimitive + Display
impl<T> Binary for NonZero<T> where T: ZeroablePrimitive + Binary
impl<T> Octal for NonZero<T> where T: ZeroablePrimitive + Octal
impl<T> LowerHex for NonZero<T> where T: ZeroablePrimitive + LowerHex
impl<T> UpperHex for NonZero<T> where T: ZeroablePrimitive + UpperHex
impl<T> LowerExp for NonZero<T> where T: ZeroablePrimitive + LowerExp
impl<T> UpperExp for NonZero<T> where T: ZeroablePrimitive + UpperExp
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L112).
