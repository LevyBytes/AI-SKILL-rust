# Testing: Running unit and integration tests

As we know testing is integral to any piece of software! Rust has first-class
support for unit and integration testing ([see this
chapter](../../book/writing-automated-tests/how-to-write-tests.md) in TRPL).

From the testing chapters linked above, we see how to write unit tests and
integration tests. Organizationally, we can place unit tests in the modules they
test and integration tests in their own `tests/` directory:

```txt
foo
├── Cargo.toml
├── src
│   └── main.rs
│   └── lib.rs
└── tests
    ├── my_test.rs
    └── my_other_test.rs
```

Each file in `tests` is a separate
[integration test](../../book/writing-automated-tests/test-organization/writing-an-integration-test-in-tests.md),
i.e. a test that is meant to test your library as if it were being called from a dependent
crate.

The [Testing](../testing/testing.md) chapter elaborates on the three different testing styles:
[Unit](../testing/unit-testing.md), [Doc](../testing/documentation-testing.md), and [Integration](../testing/integration-testing.md).

`cargo` naturally provides an easy way to run all of your tests!

```shell
$ cargo test
```

You should see output like this:

```shell
$ cargo test
   Compiling blah v0.1.0 (file:///nobackup/blah)
    Finished dev [unoptimized + debuginfo] target(s) in 0.89 secs
     Running target/debug/deps/blah-d3b32b97275ec472

running 4 tests
test test_bar ... ok
test test_baz ... ok
test test_foo_bar ... ok
test test_foo ... ok

test result: ok. 4 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out
```

You can also run tests whose name matches a pattern:

```shell
$ cargo test test_foo
```

```shell
$ cargo test test_foo
   Compiling blah v0.1.0 (file:///nobackup/blah)
    Finished dev [unoptimized + debuginfo] target(s) in 0.35 secs
     Running target/debug/deps/blah-d3b32b97275ec472

running 2 tests
test test_foo ... ok
test test_foo_bar ... ok

test result: ok. 2 passed; 0 failed; 0 ignored; 0 measured; 2 filtered out
```

One word of caution: Cargo may run multiple tests concurrently, so make sure
that they don't race with each other.

Source: [`test`](https://doc.rust-lang.org/1.100.1/rust-by-example/cargo/test.html).
