# `Stats`: `sum`, `mean` and `median`

## `sum`

```rust
fn sum(&self) -> f64
```

Required. Nightly-only: `test`.

Sum of the samples.

Note: this method sacrifices performance at the altar of accuracy
Depends on IEEE 754 arithmetic guarantees. See proof of correctness at:
["Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric
Predicates"](https://www.cs.cmu.edu/~quake-papers/robust-arithmetic.ps)

## `mean`

```rust
fn mean(&self) -> f64
```

Required. Nightly-only: `test`.

Arithmetic mean (average) of the samples: sum divided by sample-count.

See: <https://en.wikipedia.org/wiki/Arithmetic_mean>

## `median`

```rust
fn median(&self) -> f64
```

Required. Nightly-only: `test`.

Median of the samples: value separating the lower half of the samples from the higher half.
Equal to `self.percentile(50.0)`.

See: <https://en.wikipedia.org/wiki/Median>

Source: [`stats.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/stats.rs#L22).
