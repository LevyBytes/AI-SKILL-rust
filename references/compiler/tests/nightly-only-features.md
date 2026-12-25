# Unstable options, benchmarks and custom test frameworks

## Unstable options

Some CLI options are added in an "unstable" state, where they are intended for
experimentation and testing to determine if the option works correctly, has
the right design, and is useful. The option may not work correctly, break, or
change at any time. To signal that you acknowledge that you are using an
unstable option, they require passing the `-Z unstable-options` command-line
flag.

## Benchmarks

The libtest harness supports running benchmarks for functions annotated with
the `#[bench]` attribute. Benchmarks are currently unstable, and only
available on the [nightly channel](../../book/appendix/stability-without-stagnation.md). More information may be found in the
[unstable book](../../unstable-features/library-features/test-feature.md).

## Custom test frameworks

Experimental support for using custom test harnesses is available on the
[nightly channel](../../book/appendix/stability-without-stagnation.md). See [tracking issue
#50297](https://github.com/rust-lang/rust/issues/50297) and the
[custom_test_frameworks documentation](../../unstable-features/language-features/macros-and-attributes/custom-test-frameworks-feature.md) for more information.

Source: [`tests`](https://doc.rust-lang.org/1.100.1/rustc/tests/index.html#unstable-options).
