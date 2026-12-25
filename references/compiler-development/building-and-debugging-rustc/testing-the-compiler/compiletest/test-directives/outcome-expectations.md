# Controlling outcome expectations: `check-pass` to `run-crash`

See [Controlling pass/fail expectations](../ui-tests/pass-fail-expectations.md).

| Directive                   | Explanation                                 | Supported test suites                     | Possible values |
|-----------------------------|---------------------------------------------|-------------------------------------------|-----------------|
| `check-pass`                | Building (no codegen) should pass           | `ui`                                      | N/A             |
| `check-fail`                | Building (no codegen) should fail           | `ui`                                      | N/A             |
| `build-pass`                | Building should pass                        | `ui`                                      | N/A             |
| `build-fail`                | Building should fail                        | `ui`                                      | N/A             |
| `run-pass`                  | Program must exit with code `0`             | `ui`                                      | N/A             |
| `run-fail`                  | Program must exit with code `1..=127`       | `ui`                                      | N/A             |
| `run-crash`                 | Program must crash                          | `ui`                                      | N/A             |
| `run-fail-or-crash`         | Program must `run-fail` or `run-crash`      | `ui`                                      | N/A             |
| `no-pass-override`          | Ignore `--pass` flag                        | `ui`                                      | N/A             |
| `dont-check-failure-status` | Don't check exact failure status (i.e. `1`) | `ui`, `incremental`                       | N/A             |
| `failure-status`            | On failure, the compiler must exit with this status code. To expect an ICE, use `//@ failure-status: 101`. | `ui`, `incremental` | Any `u16` |
| `should-fail`               | Compiletest self-test                       | All                                       | N/A             |

Source: [`directives`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/directives.md#controlling-outcome-expectations).
