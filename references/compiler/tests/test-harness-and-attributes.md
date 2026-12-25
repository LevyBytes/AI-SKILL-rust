# Tests: building and running the harness, and test attributes

## Tests

`rustc` has a built-in facility for building and running tests for a crate.
More information about writing and running tests may be found in the [Testing
Chapter](../../book/writing-automated-tests/how-to-write-tests.md) of the Rust Programming Language book.

Tests are written as free functions with the [`#[test]`
attribute](../../language/attributes/testing/the-test-attribute.md#the-test-attribute). For example:

```rust
#[test]
fn it_works() {
    assert_eq!(2 + 2, 4);
}
```

Tests "pass" if they return without an error. They "fail" if they [panic](../../book/error-handling/unwinding-aborting-and-calling-panic.md), or
return a type such as [`Result`](../../core/result/result-module.md) that implements the [`Termination`](../../std/process/termination-trait.md) trait
with a non-zero value.

By passing the [`--test` option](../command-line-arguments/test-harness.md) to `rustc`, the compiler will build the crate
in a special mode to construct an executable that will run the tests in the
crate. The `--test` flag will make the following changes:

* The crate will be built as a `bin` [crate type](../../language/crate-types-and-linkage.md), forcing it to be an
  executable.
* Links the executable with [`libtest`](../../compiler-crates/test-harness/test-crate.md), the test harness that is part of the
  standard library, which handles running the tests.
* Synthesizes a [`main` function](../../language/main-functions-and-no-main.md) which will process command-line arguments
  and run the tests. This new `main` function will replace any existing `main`
  function as the entry point of the executable, though the existing `main`
  will still be compiled.
* Enables the [`test` cfg option](../../language/conditional-compilation/test-debug-assertions-proc-macro-and-panic.md#test), which allows your code to use conditional
  compilation to detect if it is being built as a test.
* Enables building of functions annotated with the [`test`](../../language/attributes/testing/the-test-attribute.md#the-test-attribute)
  and [`bench`](nightly-only-features.md#benchmarks) attributes, which will be run by the test
  harness.

After the executable is created, you can run it to execute the tests and
receive a report on what passes and fails. If you are using [Cargo](../../cargo/the-cargo-book.md) to manage
your project, it has a built-in [`cargo test`](../../cargo/cargo-commands/build-commands/cargo-test/cargo-test-description.md) command which handles all of
this automatically. An example of the output looks like this:

```text
running 4 tests
test it_works ... ok
test check_valid_args ... ok
test invalid_characters ... ok
test walks_the_dog ... ok

test result: ok. 4 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

> **Note**: Tests must be built with the [`unwind` panic
> strategy](../../book/error-handling/unwinding-aborting-and-calling-panic.md). This is because all tests run in the same
> process, and they are intended to catch panics, which is not possible with
> the `abort` strategy. See the unstable [`-Z panic-abort-tests`](https://github.com/rust-lang/rust/issues/67650) option for
> experimental support of the `abort` strategy by spawning tests in separate
> processes.

## Test attributes

Tests are indicated using attributes on free functions. The following
attributes are used for testing, see the linked documentation for more
details:

* [`#[test]`](../../language/attributes/testing/the-test-attribute.md#the-test-attribute) -  Indicates a function is a test to be run.
* `#[bench]` -  Indicates a function is a benchmark to be
  run. Benchmarks are currently unstable and only available in the nightly
  channel, see the [unstable docs](../../unstable-features/library-features/test-feature.md) for more details.
* [`#[should_panic]`](../../language/attributes/testing/the-should-panic-attribute.md#the-should_panic-attribute) -  Indicates that the test
  function will only pass if the function [panics](../../book/error-handling/unwinding-aborting-and-calling-panic.md).
* [`#[ignore]`](../../language/attributes/testing/the-ignore-attribute.md#the-ignore-attribute) -  Indicates that the test function will be
  compiled, but not run by default. See the [`--ignored`](filters-and-selection-options.md#--ignored) and
  [`--include-ignored`](filters-and-selection-options.md#--include-ignored) options to run these tests.

Source: [`tests`](https://doc.rust-lang.org/1.100.1/rustc/tests/index.html).
