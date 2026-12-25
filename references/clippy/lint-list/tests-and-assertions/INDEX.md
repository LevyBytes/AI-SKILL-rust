# Tests and `assert!` macros

- Open when Clippy reports `clippy::bool_assert_comparison`, which flags `assert_eq!` and similar macros that compare a value with `true` or `false`. [`clippy::bool_assert_comparison` (style)](bool-assert-comparison-lint.md).
- Open when Clippy reports `clippy::assertions_on_constants`, which flags `assert!(true)` and `assert!(false)` calls. [`clippy::assertions_on_constants` (style)](assertions-on-constants-lint.md).
- Open when Clippy reports `clippy::assertions_on_result_states`, which flags `assert!(r.is_ok())` or `assert!(r.is_err())` calls. [`clippy::assertions_on_result_states` (restriction)](assertions-on-result-states-lint.md).
- Open when Clippy reports `clippy::assert_is_empty`, which flags assertions such as `assert!(x.is_empty())` that do not show the value when they fail. [`clippy::assert_is_empty` (pedantic)](assert-is-empty-lint.md).
- Open when Clippy reports `clippy::manual_assert`, which flags an `if` that only calls `panic!`, where `assert!` would do. [`clippy::manual_assert` (pedantic)](manual-assert-lint.md).
- Open when Clippy reports `clippy::manual_assert_eq`, which flags `assert!(a == b)`, `assert!(a != b)` and their `debug_assert!` forms, where `assert_eq!` or `assert_ne!` would do. [`clippy::manual_assert_eq` (pedantic)](manual-assert-eq-lint.md).
- Open when Clippy reports `clippy::missing_assert_message`, which flags assertions without a panic message of their own. [`clippy::missing_assert_message` (restriction)](missing-assert-message-lint.md).
- Open when Clippy reports `clippy::debug_assert_with_mut_call`, which flags a call with a mutable argument inside `debug_assert!`, `debug_assert_eq!` or `debug_assert_ne!`, which release builds leave out. [`clippy::debug_assert_with_mut_call` (nursery)](debug-assert-with-mut-call-lint.md).
- Open when Clippy reports `clippy::ignore_without_reason`, which flags a bare `#[ignore]` on a test, where `#[ignore = "..."]` would say why it is skipped. [`clippy::ignore_without_reason` (pedantic)](ignore-without-reason-lint.md).
- Open when Clippy reports `clippy::should_panic_without_expect`, which flags `#[should_panic]` without the expected message. [`clippy::should_panic_without_expect` (pedantic)](should-panic-without-expect-lint.md).
- Open when Clippy reports `clippy::redundant_test_prefix`, which flags `#[test]` functions whose name starts with `test_`. [`clippy::redundant_test_prefix` (restriction)](redundant-test-prefix-lint.md).
- Open when Clippy reports `clippy::items_after_test_module`, which flags items declared after the module marked `#[cfg(test)]`. [`clippy::items_after_test_module` (style)](items-after-test-module-lint.md).
- Open when Clippy reports `clippy::tests_outside_test_module`, which flags `#[test]` functions outside a module marked `#[cfg(test)]`. [`clippy::tests_outside_test_module` (restriction)](tests-outside-test-module-lint.md).
- Open when Clippy reports `clippy::cfg_not_test`, which flags `#[cfg(not(test))]` and other `cfg` that excludes code from test builds. [`clippy::cfg_not_test` (restriction)](cfg-not-test-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
