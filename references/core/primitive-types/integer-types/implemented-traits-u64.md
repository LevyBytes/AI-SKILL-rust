# Integer types: comparison, formatting, iterator and marker traits of `u64`

## Other implemented traits

### Comparison, cloning, hashing and marker traits

```rust
impl UseCloned for u64
impl Clone for u64
impl PartialEq for u64
impl Eq for u64
impl PartialOrd for u64
impl Ord for u64
impl Default for u64
impl StructuralPartialEq for u64
impl Copy for u64
impl ConstParamTy_ for u64
impl Hash for u64
```

### Formatting and error traits

```rust
impl Binary for u64
impl Octal for u64
impl LowerHex for u64
impl UpperHex for u64
impl Debug for u64
impl Display for u64
impl LowerExp for u64
impl UpperExp for u64
impl NumBufferTrait for u64
```

### Iterator traits

```rust
impl TrustedStep for u64
impl Step for u64
impl Sum for u64
impl Product for u64
impl<'a> Sum<&'a u64> for u64
impl<'a> Product<&'a u64> for u64
```

### Other traits

```rust
impl ZeroablePrimitive for u64
impl CarryingMulAdd for u64
impl DisjointBitOr for u64
impl FunnelShift for u64
impl CarrylessMul for u64
impl VaArgSafe for u64
impl RangePattern for u64
impl Distribution<u64> for RangeFull
impl Distribution<u64> for RangeInclusive<u64>
impl AtomicPrimitive for u64
impl SimdCast for u64
impl<T, const N: usize> Select<Simd<T, N>> for u64 where T: SimdElement
impl<T, const N: usize> Select<Mask<T, N>> for u64 where T: MaskElement
impl SimdElement for u64
```

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L173), [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs).
