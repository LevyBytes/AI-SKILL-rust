# Float types: `sqrt`

Written out for `f64`; `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `sqrt`

For `f32` and `f64`:

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn sqrt(self) -> f64
```

`impl f64`. Stable since 1.0.0.

Returns the square root of a number.

Returns NaN if `self` is a negative number other than `-0.0`.

### Precision

For `f32` and `f64`:

The result of this operation is guaranteed to be the rounded
infinite-precision result. It is specified by IEEE 754 as `squareRoot`
and guaranteed not to change.

### Examples

For `f32` and `f64`:

```rust
let positive = 4.0_f64;
let negative = -4.0_f64;
let negative_zero = -0.0_f64;

assert_eq!(positive.sqrt(), 2.0);
assert!(negative.sqrt().is_nan());
assert!(negative_zero.sqrt() == negative_zero);
```

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L391), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L391), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L315).
