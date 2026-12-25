# Float types: `max` and `min`, which ignore NaN

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `max`

```rust
#[must_use = "this returns the result of the comparison, without modifying either input"]
pub const fn max(self, other: f64) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`; const is nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0; const since 1.85.0.

For all these types:

Returns the maximum of the two numbers, ignoring NaN.

If exactly one of the arguments is NaN (quiet or signaling), then the other argument is
returned. If both arguments are NaN, the return value is NaN, with the bit pattern picked
using the usual [rules for arithmetic operations](../nan-bit-patterns.md#nan-bit-patterns). If the inputs
compare equal (such as for the case of `+0.0` and `-0.0`), either input may be returned
non-deterministically.

The handling of NaNs follows the IEEE 754-2019 semantics for `maximumNumber`, treating all
NaNs the same way to ensure the operation is associative. The handling of signed zeros
follows the IEEE 754-2008 semantics for `maxNum`.

For `f64`:

```rust
let x = 1.0_f64;
let y = 2.0_f64;

assert_eq!(x.max(y), y);
assert_eq!(x.max(f64::NAN), x);
```

## `min`

```rust
#[must_use = "this returns the result of the comparison, without modifying either input"]
pub const fn min(self, other: f64) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`; const is nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0; const since 1.85.0.

For all these types:

Returns the minimum of the two numbers, ignoring NaN.

If exactly one of the arguments is NaN (quiet or signaling), then the other argument is
returned. If both arguments are NaN, the return value is NaN, with the bit pattern picked
using the usual [rules for arithmetic operations](../nan-bit-patterns.md#nan-bit-patterns). If the inputs
compare equal (such as for the case of `+0.0` and `-0.0`), either input may be returned
non-deterministically.

The handling of NaNs follows the IEEE 754-2019 semantics for `minimumNumber`, treating all
NaNs the same way to ensure the operation is associative. The handling of signed zeros
follows the IEEE 754-2008 semantics for `minNum`.

For `f64`:

```rust
let x = 1.0_f64;
let y = 2.0_f64;

assert_eq!(x.min(y), x);
assert_eq!(x.min(f64::NAN), x);
```

Examples for [`f16`, `f32` and `f128`](max-and-min-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L857), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1058), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1058), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L861).
