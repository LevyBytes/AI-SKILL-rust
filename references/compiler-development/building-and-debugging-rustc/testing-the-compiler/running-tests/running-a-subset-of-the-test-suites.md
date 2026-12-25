# Running a subset of the test suites

When working on a specific PR, you will usually want to run a smaller set of tests.
For example, a good "smoke test" that can be used after modifying rustc
to see if things are generally working correctly would be to exercise the `ui`
test suite ([`tests/ui`](https://github.com/rust-lang/rust/tree/HEAD/tests/ui)):

```text
./x test tests/ui
```

Of course, the choice of test suites is somewhat arbitrary, and may not suit the task you are doing.
For example, if you are hacking on debuginfo, you may be better off with the debuginfo test suite:

```text
./x test tests/debuginfo
```

If you only need to test a specific subdirectory of tests for any given test
suite, you can pass that directory as a filter to `./x test`:

```text
./x test tests/ui/const-generics
```

> **Note for MSYS2**
>
> On MSYS2 the paths seem to be strange and `./x test` neither recognizes
> `tests/ui/const-generics` nor `tests\ui\const-generics`. In that case, you can
> workaround it by using e.g. `./x test ui --test-args="tests/ui/const-generics"`.

Likewise, you can test a single file by passing its path:

```text
./x test tests/ui/const-generics/const-test.rs
```

`x` doesn't support running a single tool test by passing its path yet.
You'll have to use the `--test-args` argument as described [below](running-one-test-with-test-args.md#running-an-individual-test).

```text
./x test src/tools/miri --test-args tests/fail/uninit/padding-enum.rs
```

## Run only the tidy script

```text
./x test tidy
```

## Run tests on the standard library

```text
./x test --stage 0 library/std
```

Note that this only runs tests on `std`;
if you want to test `core` or other crates, you have to specify those explicitly.

## Run the tidy script and tests on the standard library

```text
./x test --stage 0 tidy library/std
```

## Run tests on the standard library using a stage 1 compiler

```text
./x test --stage 1 library/std
```

By listing which test suites you want to run,
you avoid having to run tests for components you did not change at all.

Note that bors only runs the tests with the full stage 2 build;
therefore, while the tests **usually** work fine with stage 1, there are some limitations.

## Run all tests using a stage 2 compiler

```text
./x test --stage 2
```

You almost never need to do this;
CI will run these tests for you.

Source: [`running`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/running.md#running-a-subset-of-the-test-suites).
