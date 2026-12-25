# Integer types: comparison, formatting, iterator and marker traits of `u128`

## Other implemented traits

### Comparison, cloning, hashing and marker traits

```rust
impl UseCloned for u128
impl Clone for u128
impl PartialEq for u128
impl Eq for u128
impl PartialOrd for u128
impl Ord for u128
impl Default for u128
impl StructuralPartialEq for u128
impl Copy for u128
impl ConstParamTy_ for u128
impl Hash for u128
```

### Formatting and error traits

```rust
impl Binary for u128
impl Octal for u128
impl LowerHex for u128
impl UpperHex for u128
impl Debug for u128
impl LowerExp for u128
impl UpperExp for u128
impl Display for u128
impl NumBufferTrait for u128
```

### Iterator traits

```rust
impl TrustedStep for u128
impl Step for u128
impl Sum for u128
impl Product for u128
impl<'a> Sum<&'a u128> for u128
impl<'a> Product<&'a u128> for u128
```

### Other traits

```rust
impl ZeroablePrimitive for u128
impl CarryingMulAdd for u128
impl DisjointBitOr for u128
impl FunnelShift for u128
impl CarrylessMul for u128
impl VaArgSafe for u128
impl RangePattern for u128
impl Distribution<u128> for RangeFull
impl Distribution<u128> for RangeInclusive<u128>
impl AtomicPrimitive for u128
```

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L174), [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs).
