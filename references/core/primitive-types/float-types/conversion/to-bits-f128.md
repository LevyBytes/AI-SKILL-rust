# Float types: `to_bits`, on `f128`

## `to_bits`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_bits(self) -> u128
```

`impl f128`. Nightly-only: `f128`.

Raw transmutation to `u128`.

This is currently identical to `transmute::<f128, u128>(self)` on all platforms.

See [`from_bits`](from-bits-f64-to-f128.md#from_bits) for some discussion of the
portability of this operation (there are almost no issues).

Note that this function is distinct from `as` casting, which attempts to
preserve the *numeric* value, and not the bitwise value.

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128)] {

assert_ne!((1f128).to_bits(), 1f128 as u128); // to_bits() is not casting!
assert_eq!((12.5f128).to_bits(), 0x40029000000000000000000000000000);
# }
```

Source: [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1148).
