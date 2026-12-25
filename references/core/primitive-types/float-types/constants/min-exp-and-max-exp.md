# Float types: `MIN_EXP` and `MAX_EXP`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `MIN_EXP`

For `f16`:

```rust
pub const MIN_EXP: i32 = -13
```

For `f32`:

```rust
pub const MIN_EXP: i32 = -125
```

For `f64`:

```rust
pub const MIN_EXP: i32 = -1021
```

For `f128`:

```rust
pub const MIN_EXP: i32 = -16_381
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

One greater than the minimum possible *normal* power of 2 exponent
for a significand bounded by 1 ≤ x < 2 (i.e. the IEEE definition).

This corresponds to the exact minimum possible *normal* power of 2 exponent
for a significand bounded by 0.5 ≤ x < 1 (i.e. the C definition).
In other words, all normal numbers representable by this type are
greater than or equal to 0.5 × 2<sup>MIN_EXP</sup>.

## `MAX_EXP`

For `f16`:

```rust
pub const MAX_EXP: i32 = 16
```

For `f32`:

```rust
pub const MAX_EXP: i32 = 128
```

For `f64`:

```rust
pub const MAX_EXP: i32 = 1024
```

For `f128`:

```rust
pub const MAX_EXP: i32 = 16_384
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

One greater than the maximum possible power of 2 exponent
for a significand bounded by 1 ≤ x < 2 (i.e. the IEEE definition).

This corresponds to the exact maximum possible power of 2 exponent
for a significand bounded by 0.5 ≤ x < 1 (i.e. the C definition).
In other words, all numbers representable by this type are
strictly less than 2<sup>MAX_EXP</sup>.

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L223), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L476), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L475), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L229).
