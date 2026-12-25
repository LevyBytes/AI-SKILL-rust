# Float types: `from_bits`, on `f16` and `f32`

Written out for `f32`; `f16` reads its own name there. A line that names types limits what follows to them.

## `from_bits`

For `f16`:

```rust
#[must_use]
pub const fn from_bits(v: u16) -> Self
```

`impl f16`. Nightly-only: `f16`.

Raw transmutation from `u16`.

This is currently identical to `transmute::<u16, f16>(v)` on all platforms.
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
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let v = f16::from_bits(0x4a40);
assert_eq!(v, 12.5);
# }
```

For `f32`:

```rust
#[must_use]
pub const fn from_bits(v: u32) -> Self
```

`impl f32`. Stable since 1.20.0; const since 1.83.0.

Raw transmutation from `u32`.

This is currently identical to `transmute::<u32, f32>(v)` on all platforms.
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

### Examples

For `f32`:

```rust
let v = f32::from_bits(0x41480000);
assert_eq!(v, 12.5);
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1144), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1341).
