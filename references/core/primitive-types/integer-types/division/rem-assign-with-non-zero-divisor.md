# Integer types: `%=` with a `NonZero` divisor

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `RemAssign<NonZero<u64>>`

For the unsigned types:

```rust
impl RemAssign<NonZero<u64>> for u64 {
    fn rem_assign(&mut self, other: NonZero<u64>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L502), [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459), [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs).
