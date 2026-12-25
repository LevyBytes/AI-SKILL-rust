# Integer types: comparison, formatting, iterator and marker traits of `u8`, `u16` and `u32`

Written out for `u8`; `u16` and `u32` read their own names there. A line that names types limits what follows to them.

## Other implemented traits

### Comparison, cloning, hashing and marker traits

```rust
impl UseCloned for u8
impl Clone for u8
impl PartialEq for u8
impl Eq for u8
impl PartialOrd for u8
impl Ord for u8
impl Default for u8
impl StructuralPartialEq for u8
impl Copy for u8
impl ConstParamTy_ for u8
impl Hash for u8
```

### Formatting and error traits

```rust
impl Binary for u8
impl Octal for u8
impl LowerHex for u8
impl UpperHex for u8
impl Debug for u8
impl Display for u8
impl LowerExp for u8
impl UpperExp for u8
impl NumBufferTrait for u8
```

### Iterator traits

```rust
impl TrustedStep for u8
impl Step for u8
impl Sum for u8
impl Product for u8
impl<'a> Sum<&'a u8> for u8
impl<'a> Product<&'a u8> for u8
```

### Other traits

For `u8` and `u16`:

```rust
impl ZeroablePrimitive for u8
impl CarryingMulAdd for u8
impl DisjointBitOr for u8
impl FunnelShift for u8
impl CarrylessMul for u8
impl RangePattern for u8
impl Distribution<u8> for RangeFull
impl Distribution<u8> for RangeInclusive<u8>
impl AtomicPrimitive for u8
impl SimdCast for u8
impl SimdElement for u8
```

For `u32`:

```rust
impl ZeroablePrimitive for u32
impl CarryingMulAdd for u32
impl DisjointBitOr for u32
impl FunnelShift for u32
impl CarrylessMul for u32
impl VaArgSafe for u32
impl RangePattern for u32
impl Distribution<u32> for RangeFull
impl Distribution<u32> for RangeInclusive<u32>
impl AtomicPrimitive for u32
impl SimdCast for u32
impl SimdElement for u32
```

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L170), [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs).
