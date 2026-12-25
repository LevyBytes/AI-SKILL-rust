# `run-make` tests and `build-std` tests: recipes in `rmake.rs`

## `run-make` tests

The tests in [`tests/run-make`](https://github.com/rust-lang/rust/tree/HEAD/tests/run-make) and [`tests/run-make-cargo`](https://github.com/rust-lang/rust/tree/HEAD/tests/run-make-cargo) are general-purpose
tests using Rust *recipes*, which are small programs (`rmake.rs`) allowing
arbitrary Rust code such as `rustc` invocations, and is supported by a [`run_make_support`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/run-make-support) library.
Using Rust recipes provide the ultimate in flexibility.

`run-make` tests should be used if no other test suites better suit your needs.

The `run-make-cargo` test suite additionally builds an in-tree `cargo` to support
use cases that require testing in-tree `cargo` in conjunction with in-tree `rustc`.
The `run-make` test suite does not have access to in-tree `cargo` (so it can be the
faster-to-iterate test suite).

## `build-std` tests

The tests in [`tests/build-std`](https://github.com/rust-lang/rust/tree/HEAD/tests/build-std) check that `-Zbuild-std` works.
This is currently just a run-make test suite with a single recipe.
The recipe generates test cases and runs them in parallel.

### Using Rust recipes

Each test should be in a separate directory with a `rmake.rs` Rust program,
called the *recipe*. A recipe will be compiled and executed by compiletest with
the `run_make_support` library linked in.

If you need new utilities or functionality,
consider extending and improving the [`run_make_support`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/run-make-support) library.

Compiletest directives like `//@ only-<target>` or `//@ ignore-<target>` are
supported in `rmake.rs`, like in UI tests.
However, revisions or building auxiliary via directives are not currently supported.

`rmake.rs` and `run-make-support` may *not* use any nightly/unstable features,
as they must be compilable by a stage 0 rustc that may be a beta or even stable rustc.

By default, run-make tests print each subprocess command and its stdout/stderr.
When running with `--no-capture` on `panic=abort` test suites (such as `cg_clif`),
this can flood the terminal.
Omit `--verbose-run-make-subprocess-output` to
suppress this output for passing tests - failing tests always print regardless:

```bash
./x test tests/run-make --no-capture --verbose-run-make-subprocess-output=false
```

### Quickly check if `rmake.rs` tests can be compiled

You can quickly check if `rmake.rs` tests can be compiled without having to
build stage1 rustc by forcing `rmake.rs` to be compiled with the stage0 compiler:

```bash
$ COMPILETEST_FORCE_STAGE0=1 x test --stage 0 tests/run-make/<test-name>
```

Of course, some tests will not successfully *run* in this way.

### Using rust-analyzer with `rmake.rs`

Like other test programs,
the `rmake.rs` scripts used by run-make tests do not have rust-analyzer integration by default.

To work around this when working on a particular test,
temporarily create a `Cargo.toml` file in the test's directory
(e.g. `tests/run-make/sysroot-crates-are-unstable/Cargo.toml`)
with these contents:

Be careful not to add this `Cargo.toml` or its `Cargo.lock` to your actual PR!

```toml
# Convince cargo that this isn't part of an enclosing workspace.
[workspace]

[package]
name = "rmake"
version = "0.1.0"
edition = "2021"

[dependencies]
run_make_support = { path = "../../../src/tools/run-make-support" }

[[bin]]
name = "rmake"
path = "rmake.rs"
```

Then add a corresponding entry to `"rust-analyzer.linkedProjects"`
(e.g. in `.vscode/settings.json`):

```json
"rust-analyzer.linkedProjects": [
  "tests/run-make/sysroot-crates-are-unstable/Cargo.toml"
],
```

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#run-make-tests).
