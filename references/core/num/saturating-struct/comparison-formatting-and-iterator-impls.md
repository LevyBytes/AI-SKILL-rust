# `Saturating`: comparison, `Default`, formatting, `Sum` and `Product` impls

## Comparison, cloning, hashing and marker traits

```rust
impl<T: PartialEq> StructuralPartialEq for Saturating<T>
impl<T: PartialEq> PartialEq for Saturating<T>
impl<T: Eq> Eq for Saturating<T>
impl<T: PartialOrd> PartialOrd for Saturating<T>
impl<T: Ord> Ord for Saturating<T>
impl<T: Clone> Clone for Saturating<T>
impl<T: Copy> Copy for Saturating<T>
impl<T: Default> Default for Saturating<T>
impl<T: Hash> Hash for Saturating<T>
```

## Formatting and error traits

```rust
impl<T: Debug> Debug for Saturating<T>
impl<T: Display> Display for Saturating<T>
impl<T: Binary> Binary for Saturating<T>
impl<T: Octal> Octal for Saturating<T>
impl<T: LowerHex> LowerHex for Saturating<T>
impl<T: UpperHex> UpperHex for Saturating<T>
```

## Iterator traits

```rust
impl Sum for Saturating<u8>
impl Product for Saturating<u8>
impl<'a> Sum<&'a Saturating<u8>> for Saturating<u8>
impl<'a> Product<&'a Saturating<u8>> for Saturating<u8>
impl Sum for Saturating<u16>
impl Product for Saturating<u16>
impl<'a> Sum<&'a Saturating<u16>> for Saturating<u16>
impl<'a> Product<&'a Saturating<u16>> for Saturating<u16>
impl Sum for Saturating<u32>
impl Product for Saturating<u32>
impl<'a> Sum<&'a Saturating<u32>> for Saturating<u32>
impl<'a> Product<&'a Saturating<u32>> for Saturating<u32>
impl Sum for Saturating<u64>
impl Product for Saturating<u64>
impl<'a> Sum<&'a Saturating<u64>> for Saturating<u64>
impl<'a> Product<&'a Saturating<u64>> for Saturating<u64>
impl Sum for Saturating<u128>
impl Product for Saturating<u128>
impl<'a> Sum<&'a Saturating<u128>> for Saturating<u128>
impl<'a> Product<&'a Saturating<u128>> for Saturating<u128>
impl Sum for Saturating<usize>
impl Product for Saturating<usize>
impl<'a> Sum<&'a Saturating<usize>> for Saturating<usize>
impl<'a> Product<&'a Saturating<usize>> for Saturating<usize>
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L38).
