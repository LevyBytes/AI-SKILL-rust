# `Stats`: `var`, `std_dev` and `std_dev_pct`

## `var`

```rust
fn var(&self) -> f64
```

Required. Nightly-only: `test`.

Variance of the samples: bias-corrected mean of the squares of the differences of each
sample from the sample mean. Note that this calculates the _sample variance_ rather than the
population variance, which is assumed to be unknown. It therefore corrects the `(n-1)/n`
bias that would appear if we calculated a population variance, by dividing by `(n-1)` rather
than `n`.

See: <https://en.wikipedia.org/wiki/Variance>

## `std_dev`

```rust
fn std_dev(&self) -> f64
```

Required. Nightly-only: `test`.

Standard deviation: the square root of the sample variance.

Note: this is not a robust statistic for non-normal distributions. Prefer the
`median_abs_dev` for unknown distributions.

See: <https://en.wikipedia.org/wiki/Standard_deviation>

## `std_dev_pct`

```rust
fn std_dev_pct(&self) -> f64
```

Required. Nightly-only: `test`.

Standard deviation as a percent of the mean value. See `std_dev` and `mean`.

Note: this is not a robust statistic for non-normal distributions. Prefer the
`median_abs_dev_pct` for unknown distributions.

Source: [`stats.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/stats.rs#L48).
