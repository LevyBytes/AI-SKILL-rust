# `test::test::MetricMap` struct

```rust
pub struct MetricMap(/* private fields */);
```

`test::test::MetricMap`. Nightly-only: `test`.

## `new`

```rust
pub fn new() -> MetricMap
```

`impl MetricMap`. Nightly-only: `test`.

## `insert_metric`

```rust
pub fn insert_metric(&mut self, name: &str, value: f64, noise: f64)
```

`impl MetricMap`. Nightly-only: `test`.

Insert a named `value` (+/- `noise`) metric into the map. The value
must be non-negative. The `noise` indicates the uncertainty of the
metric, which doubles as the "noise range" of acceptable
pairwise-regressions on this named value, when comparing from one
metric to the next using `compare_to_old`.

If `noise` is positive, then it means this metric is of a value
you want to see grow smaller, so a change larger than `noise` in the
positive direction represents a regression.

If `noise` is negative, then it means this metric is of a value
you want to see grow larger, so a change larger than `noise` in the
negative direction represents a regression.

## `fmt_metrics`

```rust
pub fn fmt_metrics(&self) -> String
```

`impl MetricMap`. Nightly-only: `test`.

## Trait implementations

```rust
impl Clone for MetricMap
impl StructuralPartialEq for MetricMap
impl PartialEq for MetricMap
```

Source: [`metrics.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/helpers/metrics.rs#L18).
