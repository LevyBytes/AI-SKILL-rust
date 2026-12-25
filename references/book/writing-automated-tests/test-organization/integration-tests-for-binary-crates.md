# Integration Tests for Binary Crates

If our project is a binary crate that only contains a _src/main.rs_ file and
doesn’t have a _src/lib.rs_ file, we can’t create integration tests in the
_tests_ directory and bring functions defined in the _src/main.rs_ file into
scope with a `use` statement. Only library crates expose functions that other
crates can use; binary crates are meant to be run on their own.

This is one of the reasons Rust projects that provide a binary have a
straightforward _src/main.rs_ file that calls logic that lives in the
_src/lib.rs_ file. Using that structure, integration tests _can_ test the
library crate with `use` to make the important functionality available. If the
important functionality works, the small amount of code in the _src/main.rs_
file will work as well, and that small amount of code doesn’t need to be tested.

Source: [`ch11-03`](https://doc.rust-lang.org/1.100.1/book/ch11-03-test-organization.html#integration-tests-for-binary-crates).
