# `test::bench::iter`, `benchmark` and `run_once`

## `iter`

```rust
pub fn iter<T, F>(inner: &mut F) -> Summary
where
    F: FnMut() -> T,
```

`test::bench::iter`. Nightly-only: `test`.

## `benchmark`

```rust
pub fn benchmark<F>(
    id: TestId,
    desc: TestDesc,
    monitor_ch: Sender<CompletedTest>,
    nocapture: bool,
    f: F,
)
where
    F: FnMut(&mut Bencher) -> Result<(), String>,
```

`test::bench::benchmark`. Nightly-only: `test`.

## `run_once`

```rust
pub fn run_once<F>(f: F) -> Result<(), String>
where
    F: FnMut(&mut Bencher) -> Result<(), String>,
```

`test::bench::run_once`. Nightly-only: `test`.

Source: [`bench.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/bench.rs#L123).
