# `test::test` module

- Open when setting filters, thread count, output format, shuffling or fail-fast behavior of a test run in code. [`test::test::TestOpts` struct](test-opts-struct.md).
- Open when recording one measured value together with its noise. [`test::test::Metric` struct](metric-struct.md).
- Open when collecting named measurements and telling an improvement from a regression. [`test::test::MetricMap` struct](metric-map-struct.md).
- Open when working with `Options`: options for the test run defined by the caller (instead of CLI arguments). [`test::test::Options` struct](options-struct.md).
- Open when working with `RunIgnored`: whether ignored test should be run or not. [`test::test::RunIgnored` enum](run-ignored-enum.md).
- Open when choosing whether a test runs in the current process or in a spawned subprocess. [`test::test::RunStrategy` enum](run-strategy-enum.md).
- Open when working with `ShouldPanic`: whether test is expected to panic or not. [`test::test::ShouldPanic` enum](should-panic-enum.md).
- Open when matching on whether a finished test passed, failed, was ignored, timed out or was a benchmark. [`test::test::TestResult` enum](test-result-enum.md).
- Open when working with `TestExecTime`, the measured execution time of a unit test. [`test::test::TestExecTime` struct](test-exec-time-struct.md).
- Open when working with `TestTimeOptions`: structure with parameters for calculating test execution time. [`test::test::TestTimeOptions` struct](test-time-options-struct.md).
- Open when code must parse command line arguments into test options. [`test::test::parse_opts` function](parse-opts-function.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
