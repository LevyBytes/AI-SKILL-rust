# `test::bench` module and `Bencher`

Module `test::bench`. Nightly-only: `test`.

Benchmarking module.

## `Bencher` struct

```rust
pub struct Bencher {
    pub bytes: u64,
    /* private fields */
}
```

`test::bench::Bencher`, also `test::test::Bencher`, `test::Bencher`. Nightly-only: `test`.

Manager of the benchmarking runs.

This is fed into functions marked with `#[bench]` to allow for
set-up & tear-down before running a piece of code repeatedly via a
call to `iter`.

### `iter`

```rust
pub fn iter<T, F>(&mut self, inner: F)
where
    F: FnMut() -> T,
```

`impl Bencher`. Nightly-only: `test`.

Callback for benchmark functions to run in their body.

### `bench`

```rust
pub fn bench<F>(&mut self, f: F) -> Result<Option<Summary>, String>
where
    F: FnMut(&mut Bencher) -> Result<(), String>,
```

`impl Bencher`. Nightly-only: `test`.

### Trait implementations

```rust
impl Clone for Bencher
```

Source: [`bench.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/bench.rs).
