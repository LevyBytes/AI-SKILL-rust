# Benchmarks: the `benches` directory

Benchmarks provide a way to test the performance of your code using the
[`cargo bench`](../../../cargo-commands/build-commands/cargo-bench/cargo-bench-description.md) command. They follow the same structure as [tests](tests.md),
with each benchmark function annotated with the `#[bench]` attribute.
Similarly to tests:

* Benchmarks are placed in the [`benches` directory](../../../cargo-guide/package-layout.md).
* Benchmark functions defined in libraries and binaries have access to the
  *private* API within the target they are defined in. Benchmarks in the
  `benches` directory may use the *public* API.
* [The `bench` field](test-doctest-bench-doc-and-harness.md#the-bench-field) can be used to define which targets
  are benchmarked by default.
* [The `harness` field](test-doctest-bench-doc-and-harness.md#the-harness-field) can be used to disable the
  built-in harness.

> [!NOTE]
> The [`#[bench]`
> attribute](../../../../unstable-features/library-features/test-feature.md) is currently
> unstable and only available on the [nightly channel](../../../../book/appendix/stability-without-stagnation.md). There are some
> packages available on [crates.io](https://crates.io/keywords/benchmark) that
> may help with running benchmarks on the stable channel, such as
> [Criterion](https://crates.io/crates/criterion).

Source: [`cargo-targets`](https://doc.rust-lang.org/1.100.1/cargo/reference/cargo-targets.html#benchmarks).
