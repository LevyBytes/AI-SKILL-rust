# `test_harness`: running `#[test]` functions in a doctest

With `test_harness` applied, `rustdoc` will run any contained *test functions*
instead of the (potentially implicit) `main` function.

```rust
//! ```test_harness
//! #[test]
//! #[should_panic]
//! fn abc() { assert!(false); }
//!
//! #[test]
//! fn xyz() { assert!(true); }
//! ```
```

You can read more about *test functions* in [the Book](../../../book/writing-automated-tests/how-to-write-tests.md) or in [the Rust Reference](../../../language/attributes/testing/the-test-attribute.md).

Source: [`documentation-tests`](https://doc.rust-lang.org/1.100.1/rustdoc/write-documentation/documentation-tests.html#test_harness).
