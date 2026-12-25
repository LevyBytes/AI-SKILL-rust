# `#[test]`: harness and test object generation

## Step 2: Harness generation

Now that our tests are accessible from the root of our crate, we need to do
something with them using [`rustc_ast`](ast-validation.md) generates a module like so:

```rust,ignore
#[main]
pub fn main() {
    extern crate test;
    test::test_main_env_args(&[&path::to::test1, /*...*/]);
}
```

Here `path::to::test1` is a constant of type [`test::TestDescAndFn`](../../../compiler-crates/test-harness/test-desc-and-fn-struct.md).

While this transformation is simple, it gives us a lot of insight into how tests are actually run.
The tests are aggregated into an array and passed to a test runner called `test_main_env_args`.
We'll come back to exactly what [`TestDescAndFn`](../../../compiler-crates/test-harness/test-desc-and-fn-struct.md) is,
but for now, the key takeaway is that there is a crate
called [`test`](../../../compiler-crates/test-harness/test-crate.md) that is part of Rust core, that implements all of the runtime for testing.
[`test`](../../../compiler-crates/test-harness/test-crate.md)'s interface is unstable, so the only stable way
to interact with it is through the `#[test]` macro.

## Step 3: Test object generation

If you've written tests in Rust before, you may be familiar with some of the
optional attributes available on test functions.
For example, a test can be annotated with `#[should_panic]` if we expect the test to cause a panic.
It looks something like this:

```rust,ignore
#[test]
#[should_panic]
fn foo() {
    panic!("intentional");
}
```

This means our tests are more than just simple functions, they have
configuration information as well.
`test` encodes this configuration data into a `struct` called [`TestDesc`](../../../compiler-crates/test-harness/test-desc-struct.md).
For each test function in a crate,
[`rustc_ast`](https://github.com/rust-lang/rust/tree/HEAD/compiler/rustc_ast) will parse its attributes and generate a [`TestDesc`](../../../compiler-crates/test-harness/test-desc-struct.md) instance.
It then combines the [`TestDesc`](../../../compiler-crates/test-harness/test-desc-struct.md) and test function into the
predictably named [`TestDescAndFn`](../../../compiler-crates/test-harness/test-desc-and-fn-struct.md) `struct`, that [`test_main_env_args`](../../../compiler-crates/test-harness/test-main-and-its-env-args-variants.md) operates on.
For a given test, the generated [`TestDescAndFn`](../../../compiler-crates/test-harness/test-desc-and-fn-struct.md) instance looks like so:

```rust,ignore
self::test::TestDescAndFn{
  desc: self::test::TestDesc{
    name: self::test::StaticTestName("foo"),
    ignore: false,
    should_panic: self::test::ShouldPanic::Yes,
    allow_fail: false,
  },
  testfn: self::test::StaticTestFn(||
    self::test::assert_test_result(::crate::__test_reexports::foo())),
}
```

Once we've constructed an array of these test objects, they're passed to the
test runner via the harness generated in Step 2.

## Inspecting the generated code

On `nightly` `rustc`, there's an unstable flag called `unpretty` that you can use
to print out the module source after [`macro`](macro-expansion/code-and-data-structures.md) expansion:

```bash
$ rustc my_mod.rs -Z unpretty=hir
```

Source: [`test-implementation`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/test-implementation.md#step-2-harness-generation).
