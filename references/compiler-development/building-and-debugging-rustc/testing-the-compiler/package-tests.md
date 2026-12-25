# Package tests: unit, integration and doc tests of `library/` and `compiler/`

The standard library and many of the compiler packages include typical Rust `#[test]` unit tests,
integration tests, and documentation tests.
You can pass a path to `./x test` for almost any package in the `library/` or `compiler/`
directory, and `x` will essentially run `cargo test` on that package.

Examples:

| Command                                   | Description                           |
|-------------------------------------------|---------------------------------------|
| `./x test library/std`                    | Runs tests on `std` only              |
| `./x test library/core`                   | Runs tests on `core` only             |
| `./x test compiler/rustc_data_structures` | Runs tests on `rustc_data_structures` |

The standard library relies very heavily on documentation tests to cover its functionality.
However, unit tests and integration tests can also be used as needed.
Almost all of the compiler packages have doctests disabled.

All standard library and compiler unit tests are placed in separate `tests` file
(which is enforced in [tidy](https://github.com/rust-lang/rust/blob/HEAD/src/tools/tidy/src/unit_tests.rs)).
This ensures that when the test file is changed, the crate does not need to be recompiled.
For example:

```rust,ignore
#[cfg(test)]
mod tests;
```

If it wasn't done this way, and you were working on something like `core`, that
would require recompiling the entire standard library, and the entirety of `rustc`.

`./x test` includes some CLI options for controlling the behavior with these package tests:

* `--doc` - Only runs documentation tests in the package.
* `--all-targets` - Run all tests *except* documentation tests.
* `--tests` - Only runs unit and integration tests

Source: [`intro`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/intro.md#package-tests).
