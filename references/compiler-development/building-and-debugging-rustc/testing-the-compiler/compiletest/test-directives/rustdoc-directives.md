# Rustdoc directives: `doc-flags` and suite-specific sets

| Directive   | Explanation                                                  | Supported test suites                   | Possible values           |
|-------------|--------------------------------------------------------------|-----------------------------------------|---------------------------|
| `doc-flags` | Flags passed to `rustdoc` when building the test or aux file | `rustdoc`, `rustdoc-js`, `rustdoc-json` | Any valid `rustdoc` flags |

## Test-suite-specific directives

The test suites [`rustdoc-html`](../../../../high-level-compiler-architecture/rustdoc-internals/test-suites/rustdoc-html-directives.md), [`rustdoc-js`/`rustdoc-js-std`](../../../../high-level-compiler-architecture/rustdoc-internals/test-suites/rustdoc-js-search-tests.md)
and [`rustdoc-json`](../../../../high-level-compiler-architecture/rustdoc-internals/test-suites/rustdoc-json.md) each feature an additional set of directives whose basic
syntax resembles the one of compiletest directives but which are ultimately read and checked by
separate tools.
For more information, please read their respective chapters as linked above.

Source: [`directives`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/directives.md#rustdoc).
