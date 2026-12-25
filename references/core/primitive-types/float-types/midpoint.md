# Float types: `midpoint`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn midpoint(self, other: f64) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`; const is nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.85.0; const since 1.85.0.

For all these types:

Calculates the midpoint (average) between `self` and `rhs`.

This returns NaN when *either* argument is NaN or if a combination of
+inf and -inf is provided as arguments.

## Examples

For `f16` and `f128`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

assert_eq!(1f16.midpoint(4.0), 2.5);
assert_eq!((-5.5f16).midpoint(8.0), 1.25);
# }
```

For `f32` and `f64`:

```rust
assert_eq!(1f64.midpoint(4.0), 2.5);
assert_eq!((-5.5f64).midpoint(8.0), 1.25);
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L977), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1160), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1160), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L981).
