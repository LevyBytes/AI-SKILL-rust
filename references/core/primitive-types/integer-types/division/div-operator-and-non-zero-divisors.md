# Integer types: the `/` operator, and `/`, `/=` and `%` with a `NonZero` divisor

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `Div<NonZero<u64>>`

For the unsigned types:

```rust
impl Div<NonZero<u64>> for u64 {
    fn div(self, other: NonZero<u64>) -> u64;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

Same as `self / other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

## `Div`

```rust
impl Div for i64
```

Stable since 1.0.0; const is nightly-only: `const_ops`.

This operation rounds towards zero, truncating any
fractional part of the exact result.

### Panics

For the signed types:

This operation will panic if `other == 0` or the division results in overflow.

For the unsigned types:

This operation will panic if `other == 0`.

## `DivAssign<NonZero<u64>>`

For the unsigned types:

```rust
impl DivAssign<NonZero<u64>> for u64 {
    fn div_assign(&mut self, other: NonZero<u64>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

Same as `self /= other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

## `Rem<NonZero<u64>>`

For the unsigned types:

```rust
impl Rem<NonZero<u64>> for u64 {
    fn rem(self, other: NonZero<u64>) -> u64;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L502), [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459), [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs).
