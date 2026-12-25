# Float types: `round`

Written out for `f16`; `f128` reads its own name there. A line that names types limits what follows to them.

## `round`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn round(self) -> f16
```

`impl f16`. Nightly-only: `f16`; const is nightly-only: `f16`.

Returns the nearest integer to `self`. If a value is half-way between two
integers, round away from `0.0`.

This function always returns the precise result.

### Examples

For `f16`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let f = 3.3_f16;
let g = -3.3_f16;
let h = -3.7_f16;
let i = 3.5_f16;
let j = 4.5_f16;

assert_eq!(f.round(), 3.0);
assert_eq!(g.round(), -3.0);
assert_eq!(h.round(), -4.0);
assert_eq!(i.round(), 4.0);
assert_eq!(j.round(), 5.0);
# }
```

For `f128`:

```rust
#![feature(f128)]
# #[cfg(any(miri, target_has_reliable_f128_math))] { // Miri uses softfloats, always works

let f = 3.3_f128;
let g = -3.3_f128;
let h = -3.7_f128;
let i = 3.5_f128;
let j = 4.5_f128;

assert_eq!(f.round(), 3.0);
assert_eq!(g.round(), -3.0);
assert_eq!(h.round(), -4.0);
assert_eq!(i.round(), 4.0);
assert_eq!(j.round(), 5.0);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1847), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1861).
