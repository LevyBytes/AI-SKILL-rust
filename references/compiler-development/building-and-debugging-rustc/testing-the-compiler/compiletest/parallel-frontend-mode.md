# Parallel frontend mode: `--parallel-frontend-threads`

Compiletest can be run with the `--parallel-frontend-threads` flag to run the compiler in parallel mode.
This can be used to check that the compiler produces the same output in parallel mode as in non-parallel mode, and to check for any issues that might arise in parallel mode.

To run the tests in parallel mode, you need to pass the `--parallel-frontend-threads` CLI flag:

```bash
./x test tests/ui -- --parallel-frontend-threads=N --iteration-count=M
```

Where `N` is the number of threads to use for the parallel frontend, and `M` is the number of times to run each test in parallel mode (to increase the chances of catching any non-determinism).

Also, when running with `--parallel-frontend-threads`, the `compare-output-by-lines` directive would be implied for all tests, since the output from the parallel frontend can be non-deterministic in terms of the order of lines.

The parallel frontend is available in UI tests only at the moment, and is not currently supported in other test suites.

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#parallel-frontend).
