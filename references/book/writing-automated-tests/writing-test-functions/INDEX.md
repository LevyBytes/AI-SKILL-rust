# Writing test functions

- Open when a new library project contains a `tests` module with `#[test]` and its parts need explaining. [Structuring Test Functions: The generated test module and its output](the-generated-test-module-and-its-output.md).
- Open when asking what the counts and the `Doc-tests` section of a passing run mean. [Reading a passing test summary](reading-a-passing-test-summary.md).
- Open when a run ends with `FAILED` and the report must be read. [A failing test and its report](a-failing-test-and-its-report.md).
- Open when a method such as `can_hold` returns true or false and needs a check. [Checking Results with `assert!`: testing a bool result](testing-a-bool-result-with-assert.md).
- Open when tests need `use super::*;` to see the code around them, or a second test covers the false case. [Using `super` in a test module](using-super-in-a-test-module.md).
- Open when seeing how a wrong comparison operator shows up in test output. [A bug caught by a failing `assert!`](a-bug-caught-by-a-failing-assert.md).
- Open when a returned value should equal an expected one. [Testing Equality with `assert_eq!` and `assert_ne!`: Comparing results with `assert_eq!`](comparing-results-with-assert-eq.md).
- Open when a failed equality prints two values, a compared type needs `PartialEq` and `Debug`, or a result must differ. [Reading left and right in a failure, and `assert_ne!`](reading-left-and-right-in-a-failure-and-assert.md).
- Open when a test checks that text contains a name but may change otherwise. [Adding Custom Failure Messages: passing a message to `assert!`](passing-a-message-to-assert.md).
- Open when the default report says only that an assertion failed and the value should be printed too. [A failure message that shows the actual value](a-failure-message-that-shows-the-actual-value.md).
- Open when code is right only if it panics for invalid input. [Checking for Panics with `should_panic`: marking a test with it](marking-a-test-with-should-panic.md).
- Open when the report says that a test did not panic as expected. [A `should_panic` test that fails to panic](a-should-panic-test-that-fails-to-panic.md).
- Open when a test should pass only for the right panic, given part of its text. [Checking the panic message with `expected`](checking-the-panic-message-with-expected.md).
- Open when the report says that the panic did not contain the expected string. [A `should_panic` test with the wrong message](a-should-panic-test-with-the-wrong-message.md).
- Open when a test body should use `?` and fail on any `Err`. [Using `Result<T, E>` in Tests](using-result-t-e-in-tests.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
