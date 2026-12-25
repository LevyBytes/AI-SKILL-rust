# `test::assert_test_result` function

```rust
pub fn assert_test_result<T: Termination>(result: T) -> Result<(), String>
```

`test::assert_test_result`. Nightly-only: `test`.

Invoked when unit tests terminate. Returns `Result::Err` if the test is
considered a failure. By default, invokes `report()` and checks for a `0`
result.

Source: [`test`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/lib.rs#L259).
