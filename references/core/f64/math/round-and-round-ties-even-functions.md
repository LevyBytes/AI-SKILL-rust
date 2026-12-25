# `core::f64::math`: experimental `round` and `round_ties_even`

## `round`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn round(x: f64) -> f64
```

`core::f64::math::round`. Nightly-only: `core_float_math`.

Experimental version of `round` in `core`. See [`f64::round`](../../../std/primitive-types/float-types/round-and-round-ties-even.md#round) for details.

### Examples

```rust
#![feature(core_float_math)]

use core::f64;

let f = 3.3_f64;
let g = -3.3_f64;
let h = -3.7_f64;
let i = 3.5_f64;
let j = 4.5_f64;

assert_eq!(f64::math::round(f), 3.0);
assert_eq!(f64::math::round(g), -3.0);
assert_eq!(f64::math::round(h), -4.0);
assert_eq!(f64::math::round(i), 4.0);
assert_eq!(f64::math::round(j), 5.0);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

## `round_ties_even`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn round_ties_even(x: f64) -> f64
```

`core::f64::math::round_ties_even`. Nightly-only: `core_float_math`.

Experimental version of `round_ties_even` in `core`. See [`f64::round_ties_even`](../../../std/primitive-types/float-types/round-and-round-ties-even.md#round_ties_even) for
details.

### Examples

```rust
#![feature(core_float_math)]

use core::f64;

let f = 3.3_f64;
let g = -3.3_f64;
let h = 3.5_f64;
let i = 4.5_f64;

assert_eq!(f64::math::round_ties_even(f), 3.0);
assert_eq!(f64::math::round_ties_even(g), -3.0);
assert_eq!(f64::math::round_ties_even(h), 4.0);
assert_eq!(f64::math::round_ties_even(i), 4.0);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

Source: [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1981).
