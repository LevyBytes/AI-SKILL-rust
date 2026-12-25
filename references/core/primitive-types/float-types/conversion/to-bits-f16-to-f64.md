# Float types: `to_bits`, on `f16`, `f32` and `f64`

Written out for `f64`; `f16` and `f32` read their own names there. A line that names types limits what follows to them.

## `to_bits`

For `f16`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_bits(self) -> u16
```

`impl f16`. Nightly-only: `f16`.

Raw transmutation to `u16`.

This is currently identical to `transmute::<f16, u16>(self)` on all platforms.

See [`from_bits`](from-bits-f16-to-f32.md#from_bits) for some discussion of the
portability of this operation (there are almost no issues).

Note that this function is distinct from `as` casting, which attempts to
preserve the *numeric* value, and not the bitwise value.

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

assert_ne!((1f16).to_bits(), 1f16 as u16); // to_bits() is not casting!
assert_eq!((12.5f16).to_bits(), 0x4a40);
# }
```

For `f32`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_bits(self) -> u32
```

`impl f32`. Stable since 1.20.0; const since 1.83.0.

Raw transmutation to `u32`.

This is currently identical to `transmute::<f32, u32>(self)` on all platforms.

See [`from_bits`](from-bits-f16-to-f32.md#from_bits) for some discussion of the
portability of this operation (there are almost no issues).

Note that this function is distinct from `as` casting, which attempts to
preserve the *numeric* value, and not the bitwise value.

For `f64`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_bits(self) -> u64
```

`impl f64`. Stable since 1.20.0; const since 1.83.0.

Raw transmutation to `u64`.

This is currently identical to `transmute::<f64, u64>(self)` on all platforms.

See [`from_bits`](from-bits-f64-to-f128.md#from_bits) for some discussion of the
portability of this operation (there are almost no issues).

Note that this function is distinct from `as` casting, which attempts to
preserve the *numeric* value, and not the bitwise value.

### Examples

For `f32`:

```rust
assert_ne!((1f32).to_bits(), 1f32 as u32); // to_bits() is not casting!
assert_eq!((12.5f32).to_bits(), 0x41480000);

```

For `f64`:

```rust
assert!((1f64).to_bits() != 1f64 as u64); // to_bits() is not casting!
assert_eq!((12.5f64).to_bits(), 0x4029000000000000);
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1144), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1341), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1319).
