# `cargo bench`: showing the output of passing benchmarks with `--no-capture`

## Display Options

By default the Rust test harness hides output from benchmark execution to keep
results readable. Benchmark output can be recovered (e.g., for debugging) by
passing `--no-capture` to the benchmark binaries:

```
cargo bench -- --no-capture
```

Source: [`cargo-bench`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-bench.html#display-options).
