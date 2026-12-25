# Float types: deprecated `abs_sub`

Written out for `f64`; `f32` reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn abs_sub(self, other: f64) -> f64
```

For `f32`:

`impl f32`. Stable since 1.0.0. Deprecated since 1.10.0: you probably meant `(self - other).abs()`: this operation is `(self - other).max(0.0)` except that `abs_sub` also propagates NaNs (also known as `fdimf` in C). If you truly need the positive difference, consider using that expression or the C function `fdimf`, depending on how you wish to handle NaN (please consider filing an issue describing your use-case too).

For `f64`:

`impl f64`. Stable since 1.0.0. Deprecated since 1.10.0: you probably meant `(self - other).abs()`: this operation is `(self - other).max(0.0)` except that `abs_sub` also propagates NaNs (also known as `fdim` in C). If you truly need the positive difference, consider using that expression or the C function `fdim`, depending on how you wish to handle NaN (please consider filing an issue describing your use-case too).

For all these types:

The positive difference of two numbers.

* If `self <= other`: `0.0`
* Else: `self - other`

## Unspecified precision

For `f32`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `fdimf` from libc on Unix
and Windows. Note that this might change in the future.

For `f64`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `fdim` from libc on Unix and
Windows. Note that this might change in the future.

## Examples

For `f32`:

```rust
let x = 3.0f32;
let y = -3.0f32;

let abs_difference_x = (x.abs_sub(1.0) - 2.0).abs();
let abs_difference_y = (y.abs_sub(1.0) - 0.0).abs();

assert!(abs_difference_x <= 1e-6);
assert!(abs_difference_y <= 1e-6);
```

For `f64`:

```rust
let x = 3.0_f64;
let y = -3.0_f64;

let abs_difference_x = (x.abs_sub(1.0) - 2.0).abs();
let abs_difference_y = (y.abs_sub(1.0) - 0.0).abs();

assert!(abs_difference_x < 1e-10);
assert!(abs_difference_y < 1e-10);
```

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L623), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L623).
