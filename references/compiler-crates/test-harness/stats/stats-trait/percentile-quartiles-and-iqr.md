# `Stats`: `percentile`, `quartiles` and `iqr`

## `percentile`

```rust
fn percentile(&self, pct: f64) -> f64
```

Required. Nightly-only: `test`.

Percentile: the value below which `pct` percent of the values in `self` fall. For example,
percentile(95.0) will return the value `v` such that 95% of the samples `s` in `self`
satisfy `s <= v`.

Calculated by linear interpolation between closest ranks.

See: <https://en.wikipedia.org/wiki/Percentile>

## `quartiles`

```rust
fn quartiles(&self) -> (f64, f64, f64)
```

Required. Nightly-only: `test`.

Quartiles of the sample: three values that divide the sample into four equal groups, each
with 1/4 of the data. The middle value is the median. See `median` and `percentile`. This
function may calculate the 3 quartiles more efficiently than 3 calls to `percentile`, but
is otherwise equivalent.

See also: <https://en.wikipedia.org/wiki/Quartile>

## `iqr`

```rust
fn iqr(&self) -> f64
```

Required. Nightly-only: `test`.

Inter-quartile range: the difference between the 25th percentile (1st quartile) and the 75th
percentile (3rd quartile). See `quartiles`.

See also: <https://en.wikipedia.org/wiki/Interquartile_range>

Source: [`stats.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/stats.rs#L83).
