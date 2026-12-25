# `Stats`: `median_abs_dev` and `median_abs_dev_pct`

## `median_abs_dev`

```rust
fn median_abs_dev(&self) -> f64
```

Required. Nightly-only: `test`.

Scaled median of the absolute deviations of each sample from the sample median. This is a
robust (distribution-agnostic) estimator of sample variability. Use this in preference to
`std_dev` if you cannot assume your sample is normally distributed. Note that this is scaled
by the constant `1.4826` to allow its use as a consistent estimator for the standard
deviation.

See: <https://en.wikipedia.org/wiki/Median_absolute_deviation>

## `median_abs_dev_pct`

```rust
fn median_abs_dev_pct(&self) -> f64
```

Required. Nightly-only: `test`.

Median absolute deviation as a percent of the median. See `median_abs_dev` and `median`.

Source: [`stats.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/stats.rs#L71).
