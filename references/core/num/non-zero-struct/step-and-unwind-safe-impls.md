# `NonZero`: `Step`, `TrustedStep`, `UnwindSafe` and `RefUnwindSafe` impls

## Iterator traits

```rust
impl TrustedStep for NonZero<u8>
impl TrustedStep for NonZero<u16>
impl TrustedStep for NonZero<u32>
impl TrustedStep for NonZero<u64>
impl TrustedStep for NonZero<u128>
impl TrustedStep for NonZero<usize>
impl Step for NonZero<u8>
impl Step for NonZero<u16>
impl Step for NonZero<u32>
impl Step for NonZero<u64>
impl Step for NonZero<usize>
impl Step for NonZero<u128>
```

## Other traits

```rust
impl<T> RefUnwindSafe for NonZero<T> where T: ZeroablePrimitive + RefUnwindSafe
impl<T> UnwindSafe for NonZero<T> where T: ZeroablePrimitive + UnwindSafe
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L112).
