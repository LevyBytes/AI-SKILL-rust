# Execution options of the test harness

The following options affect how tests are executed.

## `--fail-fast`

Stops tests after the first failure.

If running tests in parallel (which is the default), then tests that have already been started on
other threads will be allowed to run to completion before the process exits.

Note that when running tests in parallel, the test execution order is non-deterministic:
if multiple tests would fail, the first failure encountered will be reported.

⚠️ 🚧 This requires the `-Z unstable-options` flag.

## `--test-threads` _NUM_THREADS_

Sets the number of threads to use for running tests in parallel. By default,
uses the amount of concurrency available on the hardware as indicated by
[`available_parallelism`](../../std/thread/available-parallelism-function.md).

Deprecated: this can also be specified with the `RUST_TEST_THREADS` environment variable.

## `--force-run-in-process`

Forces the tests to run in a single process when using the [`abort` panic
strategy](../../book/error-handling/unwinding-aborting-and-calling-panic.md).

⚠️ 🚧 This only works with the unstable [`-Z panic-abort-tests`](https://github.com/rust-lang/rust/issues/67650) option, and
requires the `-Z unstable-options` flag. See [tracking issue
#67650](https://github.com/rust-lang/rust/issues/67650) for more information.

## `--ensure-time`

⚠️ 🚧 This option is [unstable](nightly-only-features.md#unstable-options), and requires the `-Z unstable-options` flag. See [tracking issue
#64888](https://github.com/rust-lang/rust/issues/64888) and the [unstable
docs](../../unstable-features/compiler-flags/analysis-and-incremental/report-time-flag.md) for more information.

## `--shuffle`

Runs the tests in random order, as opposed to the default alphabetical order.

Deprecated: this may also be specified by setting the `RUST_TEST_SHUFFLE` environment
variable to anything but `0`.

The random number generator seed that is output can be passed to
[`--shuffle-seed`](#--shuffle-seed-seed) to run the tests in the same order
again.

Note that `--shuffle` does not affect whether the tests are run in parallel. To
run the tests in random order sequentially, use `--shuffle --test-threads 1`.

⚠️ 🚧 This option is [unstable](nightly-only-features.md#unstable-options), and requires the `-Z unstable-options` flag. See [tracking issue
#89583](https://github.com/rust-lang/rust/issues/89583) for more information.

## `--shuffle-seed` _SEED_

Like [`--shuffle`](#--shuffle), but seeds the random number generator with
_SEED_. Thus, calling the test harness with `--shuffle-seed` _SEED_ twice runs
the tests in the same order both times.

_SEED_ is any 64-bit unsigned integer, for example, one produced by
[`--shuffle`](#--shuffle).

Deprecated: this can also be specified with the `RUST_TEST_SHUFFLE_SEED` environment
variable.

⚠️ 🚧 This option is [unstable](nightly-only-features.md#unstable-options), and requires the `-Z unstable-options` flag. See [tracking issue
#89583](https://github.com/rust-lang/rust/issues/89583) for more information.

Source: [`tests`](https://doc.rust-lang.org/1.100.1/rustc/tests/index.html#execution-options).
