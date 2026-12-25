# Integer types: comparison, formatting, iterator and marker traits of `i8`, `i16`, `i32` and `i64`

Written out for `i64`; `i8`, `i16` and `i32` read their own names there. A line that names types limits what follows to them.

## Other implemented traits

### Comparison, cloning, hashing and marker traits

```rust
impl UseCloned for i64
impl Clone for i64
impl PartialEq for i64
impl Eq for i64
impl PartialOrd for i64
impl Ord for i64
impl Default for i64
impl StructuralPartialEq for i64
impl Copy for i64
impl ConstParamTy_ for i64
impl Hash for i64
```

### Formatting and error traits

```rust
impl Binary for i64
impl Octal for i64
impl LowerHex for i64
impl UpperHex for i64
impl Debug for i64
impl Display for i64
impl LowerExp for i64
impl UpperExp for i64
impl NumBufferTrait for i64
```

### Iterator traits

```rust
impl TrustedStep for i64
impl Step for i64
impl Sum for i64
impl Product for i64
impl<'a> Sum<&'a i64> for i64
impl<'a> Product<&'a i64> for i64
```

### Other traits

For `i8` and `i16`:

```rust
impl ZeroablePrimitive for i8
impl CarryingMulAdd for i8
impl DisjointBitOr for i8
impl RangePattern for i8
impl Distribution<i8> for RangeFull
impl Distribution<i8> for RangeInclusive<i8>
impl AtomicPrimitive for i8
impl SimdCast for i8
impl MaskElement for i8
impl SimdElement for i8
```

For `i32` and `i64`:

```rust
impl ZeroablePrimitive for i64
impl CarryingMulAdd for i64
impl DisjointBitOr for i64
impl VaArgSafe for i64
impl RangePattern for i64
impl Distribution<i64> for RangeFull
impl Distribution<i64> for RangeInclusive<i64>
impl AtomicPrimitive for i64
impl SimdCast for i64
impl MaskElement for i64
impl SimdElement for i64
```

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L177), [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs).
