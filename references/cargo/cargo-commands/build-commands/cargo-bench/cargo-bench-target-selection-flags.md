# `cargo bench`: target selection flags `--bin`, `--example`, `--test`, `--bench` and `--all-targets`

**`--bin` *name*…**

Benchmark the specified binary. This flag may be specified multiple times
and supports common Unix glob patterns.

**`--bins`**

Benchmark all binary targets.

**`--example` *name*…**

Benchmark the specified example. This flag may be specified multiple times
and supports common Unix glob patterns.

**`--examples`**

Benchmark all example targets.

**`--test` *name*…**

Benchmark the specified integration test. This flag may be specified
multiple times and supports common Unix glob patterns.

**`--tests`**

Benchmark all targets that have the `test = true` manifest
flag set. By default this includes the library and binaries built as
unittests, and integration tests. Be aware that this will also build any
required dependencies, so the lib target may be built twice (once as a
unittest, and once as a dependency for binaries, integration tests, etc.).
Targets may be enabled or disabled by setting the `test` flag in the
manifest settings for the target.

**`--bench` *name*…**

Benchmark the specified benchmark. This flag may be specified multiple
times and supports common Unix glob patterns.

**`--benches`**

Benchmark all targets that have the `bench = true`
manifest flag set. By default this includes the library and binaries built
as benchmarks, and bench targets. Be aware that this will also build any
required dependencies, so the lib target may be built twice (once as a
benchmark, and once as a dependency for binaries, benchmarks, etc.).
Targets may be enabled or disabled by setting the `bench` flag in the
manifest settings for the target.

**`--all-targets`**

Benchmark all targets. This is equivalent to specifying `--lib --bins --tests --benches --examples`.

Source: [`cargo-bench`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-bench.html#target-selection).
