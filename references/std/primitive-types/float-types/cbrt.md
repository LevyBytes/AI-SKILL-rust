# Float types: `cbrt`

Written out for `f64`; `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `cbrt`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn cbrt(self) -> f64
```

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For `f128`:

`impl f128`. Nightly-only: `f128`.

For all these types:

Returns the cube root of a number.

### Unspecified precision

For `f32`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `cbrtf` from libc on Unix
and Windows. Note that this might change in the future.

For `f64`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `cbrt` from libc on Unix and
Windows. Note that this might change in the future.

For `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `cbrtf128` from libc on Unix
and Windows. Note that this might change in the future.

### Examples

For `f64`:

```rust
let x = 8.0_f64;

// x^(1/3) - 2 == 0
let abs_difference = (x.cbrt() - 2.0).abs();

assert!(abs_difference < 1e-10);
```

Examples for [`f32` and `f128`](cbrt-examples.md).

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L391), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L391), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L315).
