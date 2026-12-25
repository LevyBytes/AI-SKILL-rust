# `Wrapping`: comparison, `Default`, formatting, `Sum` and `Product` impls

## Comparison, cloning, hashing and marker traits

```rust
impl<T: PartialEq> StructuralPartialEq for Wrapping<T>
impl<T: PartialEq> PartialEq for Wrapping<T>
impl<T: Eq> Eq for Wrapping<T>
impl<T: PartialOrd> PartialOrd for Wrapping<T>
impl<T: Ord> Ord for Wrapping<T>
impl<T: Clone> Clone for Wrapping<T>
impl<T: Copy> Copy for Wrapping<T>
impl<T: Default> Default for Wrapping<T>
impl<T: Hash> Hash for Wrapping<T>
```

## Formatting and error traits

```rust
impl<T: Debug> Debug for Wrapping<T>
impl<T: Display> Display for Wrapping<T>
impl<T: Binary> Binary for Wrapping<T>
impl<T: Octal> Octal for Wrapping<T>
impl<T: LowerHex> LowerHex for Wrapping<T>
impl<T: UpperHex> UpperHex for Wrapping<T>
```

## Iterator traits

```rust
impl Sum for Wrapping<i8>
impl Product for Wrapping<i8>
impl<'a> Sum<&'a Wrapping<i8>> for Wrapping<i8>
impl<'a> Product<&'a Wrapping<i8>> for Wrapping<i8>
impl Sum for Wrapping<i16>
impl Product for Wrapping<i16>
impl<'a> Sum<&'a Wrapping<i16>> for Wrapping<i16>
impl<'a> Product<&'a Wrapping<i16>> for Wrapping<i16>
impl Sum for Wrapping<i32>
impl Product for Wrapping<i32>
impl<'a> Sum<&'a Wrapping<i32>> for Wrapping<i32>
impl<'a> Product<&'a Wrapping<i32>> for Wrapping<i32>
impl Sum for Wrapping<i64>
impl Product for Wrapping<i64>
impl<'a> Sum<&'a Wrapping<i64>> for Wrapping<i64>
impl<'a> Product<&'a Wrapping<i64>> for Wrapping<i64>
impl Sum for Wrapping<i128>
impl Product for Wrapping<i128>
impl<'a> Sum<&'a Wrapping<i128>> for Wrapping<i128>
impl<'a> Product<&'a Wrapping<i128>> for Wrapping<i128>
impl Sum for Wrapping<isize>
impl Product for Wrapping<isize>
impl<'a> Sum<&'a Wrapping<isize>> for Wrapping<isize>
impl<'a> Product<&'a Wrapping<isize>> for Wrapping<isize>
impl Sum for Wrapping<u8>
impl Product for Wrapping<u8>
impl<'a> Sum<&'a Wrapping<u8>> for Wrapping<u8>
impl<'a> Product<&'a Wrapping<u8>> for Wrapping<u8>
impl Sum for Wrapping<u16>
impl Product for Wrapping<u16>
impl<'a> Sum<&'a Wrapping<u16>> for Wrapping<u16>
impl<'a> Product<&'a Wrapping<u16>> for Wrapping<u16>
impl Sum for Wrapping<u32>
impl Product for Wrapping<u32>
impl<'a> Sum<&'a Wrapping<u32>> for Wrapping<u32>
impl<'a> Product<&'a Wrapping<u32>> for Wrapping<u32>
impl Sum for Wrapping<u64>
impl Product for Wrapping<u64>
impl<'a> Sum<&'a Wrapping<u64>> for Wrapping<u64>
impl<'a> Product<&'a Wrapping<u64>> for Wrapping<u64>
impl Sum for Wrapping<u128>
impl Product for Wrapping<u128>
impl<'a> Sum<&'a Wrapping<u128>> for Wrapping<u128>
impl<'a> Product<&'a Wrapping<u128>> for Wrapping<u128>
impl Sum for Wrapping<usize>
impl Product for Wrapping<usize>
impl<'a> Sum<&'a Wrapping<usize>> for Wrapping<usize>
impl<'a> Product<&'a Wrapping<usize>> for Wrapping<usize>
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L43).
