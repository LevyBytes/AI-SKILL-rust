# Integer types: the `%` operator

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `Rem`

```rust
impl Rem for i64
```

Stable since 1.0.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`. The
result has the same sign as the left operand.

### Panics

For the signed types:

This operation will panic if `other == 0` or if `self / other` results in overflow.

For the unsigned types:

This operation will panic if `other == 0`.

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L502), [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459), [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs).
