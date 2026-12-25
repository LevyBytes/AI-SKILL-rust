# Profiling the compiler: which tool to use

This section talks about how to profile the compiler and find out where it spends its time.

Depending on what you're trying to measure, there are several different approaches:

- If you want to see if a PR improves or regresses compiler performance,
  see the [rustc-perf chapter](../testing-the-compiler/performance-testing.md) for requesting a benchmarking run.

- If you want a medium-to-high level overview of where `rustc` is spending its time:
  - The `-Z self-profile` flag and [measureme](https://github.com/rust-lang/measureme) tools offer a query-based approach to profiling.
    See [their docs](https://github.com/rust-lang/measureme/blob/master/summarize/README.md) for more information.

- If you want function level performance data or even just more details than the above approaches:
  - Consider using a native code profiler such as [perf](recording-with-perf.md)
  - or [tracy](https://github.com/nagisa/rust_tracy_client) for a nanosecond-precision,
    full-featured graphical interface.

- If you want a nice visual representation of the compile times of your crate graph,
  you can use [cargo's `--timings` flag](../../../cargo/cargo-reference/reporting-build-timings.md),
  e.g. `cargo build --timings`.
  You can use this flag on the compiler itself with `./x build compiler --timings`

- If you want to profile memory usage, you can use various tools depending on what operating system
  you are using.
  - For Windows, read our [WPA guide](windows-recording-with-wpr.md).

Source: [`profiling`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/profiling.md).
