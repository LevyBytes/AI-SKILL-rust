# Float types: `from_bits`, on `f64` and `f128`

Written out for `f64`; `f128` reads its own name there. A line that names types limits what follows to them.

## `from_bits`

For `f64`:

```rust
#[must_use]
pub const fn from_bits(v: u64) -> Self
```

`impl f64`. Stable since 1.20.0; const since 1.83.0.

Raw transmutation from `u64`.

This is currently identical to `transmute::<u64, f64>(v)` on all platforms.
It turns out this is incredibly portable, for two reasons:

* Floats and Ints have the same endianness on all supported platforms.
* IEEE 754 very precisely specifies the bit layout of floats.

[Signaling NaNs before the 2008 version of IEEE 754, on MIPS and x86](../../../num/f16b-from-bits-and-to-bits.md#from_bits).

[The exact bits of a NaN are preserved, not whether it signals](../../../num/f16b-from-bits-and-to-bits.md#from_bits).

If the results of this method are only manipulated by the same
architecture that produced them, then there is no portability concern.

If the input isn't NaN, then there is no portability concern.

If you don't care about signaling-ness (very likely), then there is no
portability concern.

Note that this function is distinct from `as` casting, which attempts to
preserve the *numeric* value, and not the bitwise value.

For `f128`:

```rust
#[must_use]
pub const fn from_bits(v: u128) -> Self
```

`impl f128`. Nightly-only: `f128`.

Raw transmutation from `u128`.

This is currently identical to `transmute::<u128, f128>(v)` on all platforms.
It turns out this is incredibly portable, for two reasons:

* Floats and Ints have the same endianness on all supported platforms.
* IEEE 754 very precisely specifies the bit layout of floats.

[Signaling NaNs before the 2008 version of IEEE 754, on MIPS and x86](../../../num/f16b-from-bits-and-to-bits.md#from_bits).

[The exact bits of a NaN are preserved, not whether it signals](../../../num/f16b-from-bits-and-to-bits.md#from_bits).

If the results of this method are only manipulated by the same
architecture that produced them, then there is no portability concern.

If the input isn't NaN, then there is no portability concern.

If you don't care about signalingness (very likely), then there is no
portability concern.

Note that this function is distinct from `as` casting, which attempts to
preserve the *numeric* value, and not the bitwise value.

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128)] {

let v = f128::from_bits(0x40029000000000000000000000000000);
assert_eq!(v, 12.5);
# }
```

### Examples

For `f64`:

```rust
let v = f64::from_bits(0x4029000000000000);
assert_eq!(v, 12.5);
```

Source: [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1319), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1148).
