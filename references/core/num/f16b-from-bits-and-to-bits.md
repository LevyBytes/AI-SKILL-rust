# `f16b`: raw bits with `from_bits` and `to_bits`

## `from_bits`

```rust
#[must_use]
pub const fn from_bits(bits: u16) -> Self
```

`impl f16b`. Nightly-only: `f16b`.

Raw transmutation from `u16`.

This is currently identical to `transmute::<u16, f16b>(v)` on all platforms.
It turns out this is incredibly portable, for two reasons:

* Floats and Ints have the same endianness on all supported platforms.
* IEEE 754 very precisely specifies the bit layout of floats.

However there is one caveat: prior to the 2008 version of IEEE 754, how
to interpret the NaN signaling bit wasn't actually specified. Most platforms
(notably x86 and ARM) picked the interpretation that was ultimately
standardized in 2008, but some didn't (notably MIPS). As a result, all
signaling NaNs on MIPS are quiet NaNs on x86, and vice-versa.

Rather than trying to preserve signaling-ness cross-platform, this
implementation favors preserving the exact bits. This means that
any payloads encoded in NaNs will be preserved even if the result of
this method is sent over the network from an x86 machine to a MIPS one.

If the results of this method are only manipulated by the same
architecture that produced them, then there is no portability concern.

If the input isn't NaN, then there is no portability concern.

If you don't care about signalingness (very likely), then there is no
portability concern.

Note that this function is distinct from `as` casting, which attempts to
preserve the *numeric* value, and not the bitwise value.

```rust,no_run
#![feature(f16b)]
# #[cfg(target_has_reliable_f16b)] {
use core::num::f16b;

let v = f16b::from_bits(0x4148);
assert_eq!(f32::from(v), 12.5);
# }
```

## `to_bits`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_bits(self) -> u16
```

`impl f16b`. Nightly-only: `f16b`.

Raw transmutation to `u16`.

This is currently identical to `transmute::<f16b, u16>(self)` on all platforms.

See [`from_bits`](#from_bits) for some discussion of the
portability of this operation (there are almost no issues).

Note that this function is distinct from `as` casting, which attempts to
preserve the *numeric* value, and not the bitwise value.

```rust,no_run
#![feature(f16b)]
# #[cfg(target_has_reliable_f16b)] {
use core::num::f16b;

assert_eq!(f16b::from_bits(0x4148).to_bits(), 0x4148);
# }
```

Source: [`bfloat.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/bfloat.rs#L77).
