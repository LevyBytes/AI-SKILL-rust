# Test organization

- Open when choosing which of the two kinds a check belongs to. [Test Organization: unit tests compared with integration tests](unit-tests-compared-with-integration-tests.md).
- Open when placing tests next to the code, or testing a private function. [Unit Tests in a `#[cfg(test)]` module](unit-tests.md).
- Open when a library should be tested through its public API in separate files. [Integration Tests: The `tests` Directory](writing-an-integration-test-in-tests.md).
- Open when only the tests of one file in `tests` should run, or a section is missing after a failed unit test. [Running one integration test file with `--test`](running-one-integration-test-file.md).
- Open when a `common.rs` helper file appears in the results with `running 0 tests`. [Submodules in Integration Tests: Shared helper code that shows up as a test](shared-helper-code-that-shows-up-as-a-test.md).
- Open when setup code should be used by several test files without being a test crate. [Moving shared test helpers to `common/mod.rs`](moving-shared-test-helpers-to-common-mod-rs.md).
- Open when a project has only `src/main.rs` and tests cannot import its functions. [Integration Tests for Binary Crates](integration-tests-for-binary-crates.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
