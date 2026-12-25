# `-C profile-generate`, `-C profile-use`, `-C profile-sample-use` and `-C instrument-coverage`: instrumented builds

## profile-generate

This flag allows for creating instrumented binaries that will collect
profiling data for use with profile-guided optimization (PGO). The flag takes
an optional argument which is the path to a directory into which the
instrumented binary will emit the collected data. See the chapter on
[profile-guided optimization](../../profile-guided-optimization/what-it-does-and-which-method-to-choose.md) for more information.

## profile-use

This flag specifies the profiling data file to be used for profile-guided
optimization (PGO). The flag takes a mandatory argument which is the path
to a valid `.profdata` file. See the chapter on
[profile-guided optimization](../../profile-guided-optimization/what-it-does-and-which-method-to-choose.md) for more information.

## profile-sample-use

This flag specifies the profiling data file to be used for sample-based
profile-guided optimization (SPGO). The flag takes a mandatory argument which
is the path to a valid `.prof` file. See the chapter on
[profile-guided optimization](../../profile-guided-optimization/what-it-does-and-which-method-to-choose.md) for more information.
The `-Zdebuginfo-for-profiling` can be used to improve the quality of the
profiling data.

## instrument-coverage

This option enables instrumentation-based code coverage support. See the
chapter on [instrumentation-based code coverage](../../instrumentation-based-code-coverage/how-coverage-works.md) for more information.

Note that while the `-C instrument-coverage` option is stable, the profile data
format produced by the resulting instrumentation may change, and may not work
with coverage tools other than those built and shipped with the compiler.

Source: [`codegen-options`](https://doc.rust-lang.org/1.100.1/rustc/codegen-options/index.html#profile-generate).
