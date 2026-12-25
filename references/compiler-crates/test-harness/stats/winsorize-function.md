# `test::stats::winsorize` function

```rust
pub fn winsorize(samples: &mut [f64], pct: f64)
```

`test::stats::winsorize`. Nightly-only: `test`.

Winsorize a set of samples, replacing values above the `100-pct` percentile
and below the `pct` percentile with those percentiles themselves. This is a
way of minimizing the effect of outliers, at the cost of biasing the sample.
It differs from trimming in that it does not change the number of samples,
just changes the values of those that are outliers.

See: <https://en.wikipedia.org/wiki/Winsorising>

Source: [`stats.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/stats.rs#L289).
