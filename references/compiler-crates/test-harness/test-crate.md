# `test` crate

Support code for rustc's built in unit-test and micro-benchmarking
framework.

Almost all user code will only be interested in `Bencher` and
`black_box`. All other interactions (such as writing tests and
benchmarks themselves) should be done via the `#[test]` and
`#[bench]` attributes.

See the [Testing Chapter](../../book/writing-automated-tests/how-to-write-tests.md) of the book for more
details.

Source: [`test`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/lib.rs).
