# Integer types: comparison, formatting, iterator and marker traits of `i128` and `isize`

Written out for `i128`; `isize` reads its own name there. A line that names types limits what follows to them.

## Other implemented traits

### Comparison, cloning, hashing and marker traits

```rust
impl UseCloned for i128
impl Clone for i128
impl PartialEq for i128
impl Eq for i128
impl PartialOrd for i128
impl Ord for i128
impl Default for i128
impl StructuralPartialEq for i128
impl Copy for i128
impl ConstParamTy_ for i128
impl Hash for i128
```

### Formatting and error traits

For `i128`:

```rust
impl Binary for i128
impl Octal for i128
impl LowerHex for i128
impl UpperHex for i128
impl Debug for i128
impl LowerExp for i128
impl UpperExp for i128
impl Display for i128
impl NumBufferTrait for i128
```

For `isize`:

```rust
impl Binary for isize
impl Octal for isize
impl LowerHex for isize
impl UpperHex for isize
impl Debug for isize
impl Display for isize
impl LowerExp for isize
impl UpperExp for isize
impl NumBufferTrait for isize
```

### Iterator traits

```rust
impl TrustedStep for i128
impl Step for i128
impl Sum for i128
impl Product for i128
impl<'a> Sum<&'a i128> for i128
impl<'a> Product<&'a i128> for i128
```

### Other traits

For `i128`:

```rust
impl ZeroablePrimitive for i128
impl CarryingMulAdd for i128
impl DisjointBitOr for i128
impl VaArgSafe for i128
impl RangePattern for i128
impl Distribution<i128> for RangeFull
impl Distribution<i128> for RangeInclusive<i128>
impl AtomicPrimitive for i128
```

For `isize`:

```rust
impl ZeroablePrimitive for isize
impl CarryingMulAdd for isize
impl DisjointBitOr for isize
impl VaArgSafe for isize
impl RangePattern for isize
impl Distribution<isize> for RangeFull
impl Distribution<isize> for RangeInclusive<isize>
impl AtomicPrimitive for isize
impl SimdCast for isize
impl MaskElement for isize
impl SimdElement for isize
```

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L181), [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs).
