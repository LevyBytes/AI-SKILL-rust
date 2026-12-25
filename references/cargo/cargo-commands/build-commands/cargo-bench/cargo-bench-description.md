# `cargo bench` command: synopsis, description and examples

## NAME

cargo-bench --- Execute benchmarks of a package

## SYNOPSIS

`cargo bench` [_options_] [_benchname_] [`--` _bench-options_]

## DESCRIPTION

Compile and execute benchmarks.

The benchmark filtering argument _benchname_ and all the arguments following
the two dashes (`--`) are passed to the benchmark binaries and thus to
_libtest_ (rustc's built in unit-test and micro-benchmarking framework). If
you are passing arguments to both Cargo and the binary, the ones after `--` go
to the binary, the ones before go to Cargo. For details about libtest's
arguments see the output of `cargo bench -- --help` and check out the rustc
book's chapter on how tests work at
[https://doc.rust-lang.org/rustc/tests/index.html](../../../../compiler/tests/test-harness-and-attributes.md).

As an example, this will run only the benchmark named `foo` (and skip other
similarly named benchmarks like `foobar`):

```
cargo bench -- foo --exact
```

Benchmarks are built with the `--test` option to `rustc` which creates a
special executable by linking your code with libtest. The executable
automatically runs all functions annotated with the `#[bench]` attribute.
Cargo passes the `--bench` flag to the test harness to tell it to run
only benchmarks, regardless of whether the harness is libtest or a custom harness.

The libtest harness may be disabled by setting `harness = false` in the target
manifest settings, in which case your code will need to provide its own `main`
function to handle running benchmarks.

> **Note**: The
> [`#[bench]` attribute](../../../../unstable-features/library-features/test-feature.md)
> is currently unstable and only available on the
> [nightly channel](../../../../book/appendix/stability-without-stagnation.md).
> There are some packages available on
> [crates.io](https://crates.io/keywords/benchmark) that may help with
> running benchmarks on the stable channel, such as
> [Criterion](https://crates.io/crates/criterion).

By default, `cargo bench` uses the [`bench` profile](../../../cargo-reference/profiles/default-settings-of-built-in-profiles.md#bench), which enables
optimizations and disables debugging information. If you need to debug a
benchmark, you can use the `--profile=debug` command-line option to switch to
the debug profile. You can then run the debug-enabled benchmark within a
debugger.

### Working directory of benchmarks

The working directory of every benchmark is set to the root directory of the 
package the benchmark belongs to.
Setting the working directory of benchmarks to the package's root directory 
makes it possible for benchmarks to reliably access the package's files using 
relative paths, regardless from where `cargo bench` was executed from.

## ENVIRONMENT

See [the reference](../../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Build and execute all the benchmarks of the current package:

   ```
   cargo bench
   ```

2. Run only a specific benchmark within a specific benchmark target:

   ```
   cargo bench --bench bench_name -- modname::some_benchmark
   ```

## SEE ALSO

[cargo(1)](../../general-commands/cargo-description.md), [cargo-test(1)](../cargo-test/cargo-test-description.md)

Source: [`cargo-bench`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-bench.html).
