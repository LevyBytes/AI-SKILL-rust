# Integer types: comparison, formatting, iterator and marker traits of `usize`

## Other implemented traits

### Comparison, cloning, hashing and marker traits

```rust
impl UseCloned for usize
impl Clone for usize
impl PartialEq for usize
impl Eq for usize
impl PartialOrd for usize
impl Ord for usize
impl Default for usize
impl StructuralPartialEq for usize
impl Copy for usize
impl ConstParamTy_ for usize
impl Hash for usize
```

### Formatting and error traits

```rust
impl Binary for usize
impl Octal for usize
impl LowerHex for usize
impl UpperHex for usize
impl Debug for usize
impl Display for usize
impl LowerExp for usize
impl UpperExp for usize
impl NumBufferTrait for usize
```

### Iterator traits

```rust
impl TrustedStep for usize
impl Step for usize
impl Sum for usize
impl Product for usize
impl<'a> Sum<&'a usize> for usize
impl<'a> Product<&'a usize> for usize
```

### Other traits

```rust
impl ZeroablePrimitive for usize
impl CarryingMulAdd for usize
impl DisjointBitOr for usize
impl FunnelShift for usize
impl CarrylessMul for usize
impl SliceIndex<ByteStr> for usize
impl VaArgSafe for usize
impl RangePattern for usize
impl Distribution<usize> for RangeFull
impl Distribution<usize> for RangeInclusive<usize>
impl AtomicPrimitive for usize
impl<T> SliceIndex<[T]> for usize
impl GetDisjointMutIndex for usize
impl SimdCast for usize
impl SimdElement for usize
```

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L169), [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs).
