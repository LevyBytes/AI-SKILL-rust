# Gathering a perf profile from a `perf.rust-lang.org` test

Often we want to analyze a specific test from `perf.rust-lang.org`.
The easiest way to do that is to use the [rustc-perf](https://github.com/rust-lang/rustc-perf)
benchmarking suite, this approach is described [here](rustc-perf-with-x-perf.md).

Instead of using the benchmark suite CLI, you can also profile the benchmarks manually.
First, you need to clone the [rustc-perf](https://github.com/rust-lang/rustc-perf) repository:

```bash
$ git clone https://github.com/rust-lang/rustc-perf
```

and then find the source code of the test that you want to profile.
Sources for the tests are found in [the `collector/compile-benchmarks` directory](https://github.com/rust-lang/rustc-perf/tree/master/collector/compile-benchmarks)
and [the `collector/runtime-benchmarks` directory](https://github.com/rust-lang/rustc-perf/tree/master/collector/runtime-benchmarks).
So let's go into the directory of a specific test; we'll use `clap-rs` as an example:

```bash
cd collector/compile-benchmarks/clap-3.1.6
```

In this case, let's say we want to profile the `cargo check` performance.
In that case, I would first run some basic commands to build the dependencies:

```bash
# Setup: first clean out any old results and build the dependencies:
cargo +<toolchain> clean
CARGO_INCREMENTAL=0 cargo +<toolchain> check
```

(Again, `<toolchain>` should be replaced with the name of the toolchain we made in the first step.)

Next: we want record the execution time for *just* the clap-rs crate,
running cargo check.
I tend to use `cargo rustc` for this, since it
also allows me to add explicit flags, which we'll do later on.

```bash
touch src/lib.rs
CARGO_INCREMENTAL=0 perf record -F99 --call-graph dwarf cargo rustc --profile check --lib
```

Note that final command: it's a doozy!
It uses the `cargo rustc` command, which executes rustc with (potentially) additional options;
the `--profile check` and `--lib` options specify that we are doing a
`cargo check` execution, and that this is a library (not a binary).

At this point, we can use `perf` tooling to analyze the results.
For example:

```bash
perf report
```

This opens up an interactive TUI program.
In simple cases, that can be helpful.
For more detailed examination, the [`perf-focus` tool](https://github.com/nikomatsakis/perf-focus) can be helpful; it is covered below.

**A note of caution.** Each of the rustc-perf tests is its own special snowflake.
  In particular, some of them are not libraries, in which
  case you would want to do `touch src/main.rs` and avoid passing `--lib`.
  I'm not sure how best to tell which test is which to be honest.

Source: [`with-perf`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/profiling/with-perf.md#gathering-a-perf-profile-from-a-perfrust-langorg-test).
