# `test::bench::BenchSamples` and `fmt_bench_samples`

## `BenchSamples` struct

```rust
pub struct BenchSamples {
    pub ns_iter_summ: Summary,
    pub mb_s: usize,
}
```

`test::bench::BenchSamples`. Nightly-only: `test`.

### Trait implementations

```rust
impl Debug for BenchSamples
impl Clone for BenchSamples
impl StructuralPartialEq for BenchSamples
impl PartialEq for BenchSamples
```

## `fmt_bench_samples`

```rust
pub fn fmt_bench_samples(bs: &BenchSamples) -> String
```

`test::bench::fmt_bench_samples`. Nightly-only: `test`.

Source: [`bench.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/bench.rs#L60).
