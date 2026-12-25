# UI test walkthrough, steps 1 and 2: add a file and generate its expected output

The following is a basic guide for creating a [UI test](../compiletest/ui-tests/what-ui-tests-check-and-their-files.md), which is one of
the most common compiler tests.
For this tutorial, we'll be adding a test for an async error message.

## Step 1: Add a test file

The first step is to create a Rust source file somewhere in the [`tests/ui`](https://github.com/rust-lang/rust/tree/HEAD/tests/ui/)
tree.
When creating a test, do your best to find a good location and name (see
[Test organization](../compiletest/ui-tests/test-organization.md) for more).
Since naming is the
hardest part of development, everything should be downhill from here!

Let's place our async test at `tests/ui/async-await/await-without-async.rs`:

```rust,ignore
// Provide diagnostics when the user writes `await` in a non-`async` function.
//@ edition:2018

async fn foo() {}

fn bar() {
    foo().await
}

fn main() {}
```

A few things to notice about our test:

- The top should start with a short comment that [explains what the test is
  for](comment-explaining-the-test.md).
- The `//@ edition:2018` comment is called a [directive](../compiletest/test-directives/directive-syntax-and-listing.md) which
  provides instructions to compiletest on how to build the test.
  Here we need to
  set the edition for `async` to work (the default is edition 2015).
- Following that is the source of the test.
  Try to keep it succinct and to the point.
  This may require some effort if you are trying to minimize an example
  from a bug report.
- We end this test with an empty `fn main` function.
  This is because the default
  for UI tests is a `bin` crate-type, and we don't want the "main not found"
  error in our test.
  Alternatively, you could add `#![crate_type="lib"]`.

## Step 2: Generate the expected output

The next step is to create the expected output snapshots from the compiler.
This can be done with the `--bless` option:

```sh
./x test tests/ui/async-await/await-without-async.rs --bless
```

This will build the compiler (if it hasn't already been built), compile the
test, and place the output of the compiler in a file called
`tests/ui/async-await/await-without-async.stderr`.

However, this step will fail!
You should see an error message, something like this:

> error: /rust/tests/ui/async-await/await-without-async.rs:7: unexpected
> error: '7:10: 7:16: `await` is only allowed inside `async` functions and
> blocks E0728'

This is because the stderr contains errors which were not matched by error
annotations in the source file.

Source: [`adding`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/adding.md#ui-test-walkthrough).
