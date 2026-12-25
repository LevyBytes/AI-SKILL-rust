# Float types: `RADIX`, `BITS` and `MANTISSA_DIGITS`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `RADIX`

```rust
pub const RADIX: u32 = 2
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

The radix or base of the internal representation of `f64`.

## `BITS`

For `f16`:

```rust
pub const BITS: u32 = 16
```

For `f32`:

```rust
pub const BITS: u32 = 32
```

For `f64`:

```rust
pub const BITS: u32 = 64
```

For `f128`:

```rust
pub const BITS: u32 = 128
```

For all these types:

`impl f64`. Nightly-only: `float_bits_const`.

The size of this float type in bits.

## `MANTISSA_DIGITS`

For `f16`:

```rust
pub const MANTISSA_DIGITS: u32 = 11
```

For `f32`:

```rust
pub const MANTISSA_DIGITS: u32 = 24
```

For `f64`:

```rust
pub const MANTISSA_DIGITS: u32 = 53
```

For `f128`:

```rust
pub const MANTISSA_DIGITS: u32 = 113
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

Number of significant digits in base 2.

Note that the size of the mantissa in the bitwise representation is one
smaller than this since the leading 1 is not stored explicitly.

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L154), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L408), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L408), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L160).
