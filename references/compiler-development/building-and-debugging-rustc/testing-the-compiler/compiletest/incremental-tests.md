# Incremental tests in `tests/incremental`

The tests in [`tests/incremental`](https://github.com/rust-lang/rust/tree/7b42543/tests/incremental) exercise incremental compilation.
They use [`revisions` directive](revisions.md) to tell compiletest to run the compiler in a
series of steps.

Compiletest starts with an empty directory with the `-C incremental` flag, and
then runs the compiler for each revision, reusing the incremental results from previous steps.

Each revision name must start with one of:

* `cpass` - the test must compile successfully (check build, no codegen)
* `bfail` - the test must fail to compile (full build, with codegen)
* `bpass` - the test must compile successully (full build, with codegen)
* `rpass` - the test must compile and run successfully

To make the revisions unique, you should add a suffix like `rpass1` and `rpass2`.

To simulate changing the source,
compiletest also passes a `--cfg` flag with the current revision name.

For example, this will run twice, simulating changing a function:

```rust,ignore
//@ revisions: rpass1 rpass2

#[cfg(rpass1)]
fn foo() {
    println!("one");
}

#[cfg(rpass2)]
fn foo() {
    println!("two");
}

fn main() { foo(); }
```

Incremental tests support the `forbid-output` directive to specify that a certain
substring must not appear anywhere in the compiler output.
This can be useful to ensure certain errors do not appear, but this can be fragile as error messages
change over time, and a test may no longer be checking the right thing but will still pass.

Incremental tests may use the attribute `#[rustc_clean(...)]` attribute.
This attribute compares the fingerprint from the current compilation session with the previous one.
The first revision should never have an active `rustc_clean` attribute, since it will always be dirty.

In the default mode, it asserts that the fingerprints must be the same.
The attribute takes the following arguments:

* `cfg="<cond>"` - checks the cfg condition `<cond>`, and only runs the check if the config condition evaluates to true.
  This can be used to only run the `rustc_clean` attribute in a specific revision.
* `except="<query1>,<query2>,..."` - asserts that the query results for the listed queries must be different,
  rather than the same.
* `loaded_from_disk="<query1>,<query2>,..."` - asserts that the query results for the listed queries
  were actually loaded from disk (not just marked green).
  This can be useful to ensure that a test is actually exercising the deserialization
  logic for a particular query result.
  This can be combined with `except`.

A simple example of a test using `rustc_clean` is the [hello_world test](https://github.com/rust-lang/rust/blob/646a3f8c15baefb98dc6e0c1c1ba3356db702d2a/tests/incremental/hello_world.rs).

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#incremental-tests).
