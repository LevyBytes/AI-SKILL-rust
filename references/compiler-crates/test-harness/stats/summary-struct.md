# `test::stats::Summary` struct

```rust
pub struct Summary {
    pub sum: f64,
    pub min: f64,
    pub max: f64,
    pub mean: f64,
    pub median: f64,
    pub var: f64,
    pub std_dev: f64,
    pub std_dev_pct: f64,
    pub median_abs_dev: f64,
    pub median_abs_dev_pct: f64,
    pub quartiles: (f64, f64, f64),
    pub iqr: f64,
}
```

`test::stats::Summary`. Nightly-only: `test`.

Extracted collection of all the summary statistics of a sample set.

## `new`

```rust
pub fn new(samples: &[f64]) -> Summary
```

`impl Summary`. Nightly-only: `test`.

Constructs a new summary of a sample set.

## Trait implementations

```rust
impl Debug for Summary
impl Clone for Summary
impl StructuralPartialEq for Summary
impl PartialEq for Summary
impl Copy for Summary
```

Source: [`stats.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/stats.rs#L103).
