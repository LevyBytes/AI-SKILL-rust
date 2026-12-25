# `test::bench::black_box` function

```rust
pub fn black_box<T>(dummy: T) -> T
```

`test::bench::black_box`, also `test::black_box`. Nightly-only: `test`.

An identity function that *__hints__* to the compiler to be maximally pessimistic about what
`black_box` could do.

See [`std::hint::black_box`](../../../core/hint/black-box-function.md) for details.

Source: [`bench.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/bench.rs#L20).
