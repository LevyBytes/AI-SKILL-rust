# `cargo bench`: parallel jobs and miscellaneous options with `--jobs`

The `--jobs` argument affects the building of the benchmark executable but
does not affect how many threads are used when running the benchmarks. The
Rust test harness runs benchmarks serially in a single thread.

**`-j` *N***, **`--jobs` *N***

Number of parallel jobs to run. May also be specified with the
`build.jobs` [config value](../../../cargo-reference/configuration/config-files-and-precedence.md). Defaults to
the number of logical CPUs. If negative, it sets the maximum number of
parallel jobs to the number of logical CPUs plus provided value. If
a string `default` is provided, it sets the value back to defaults.
Should not be 0.

While `cargo bench` involves compilation, it does not provide a `--keep-going`
flag. Use `--no-fail-fast` to run as many benchmarks as possible without
stopping at the first failure. To "compile" as many benchmarks as possible, use
`--benches` to build benchmark binaries separately. For example:

```
cargo build --benches --release --keep-going
cargo bench --no-fail-fast
```

Source: [`cargo-bench`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-bench.html#miscellaneous-options).
