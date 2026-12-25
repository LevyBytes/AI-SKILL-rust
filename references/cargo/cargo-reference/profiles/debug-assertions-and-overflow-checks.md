# Runtime check settings: `debug-assertions` and `overflow-checks`

## debug-assertions

The `debug-assertions` setting controls the [`-C debug-assertions` flag](../../../compiler/command-line-arguments/codegen-options/debug-assertions-and-overflow-checks.md#debug-assertions) which
turns `cfg(debug_assertions)` [conditional compilation](../../../language/conditional-compilation/test-debug-assertions-proc-macro-and-panic.md#debug_assertions) on or off. Debug
assertions are intended to include runtime validation which is only available
in debug/development builds. These may be things that are too expensive or
otherwise undesirable in a release build. Debug assertions enables the
[`debug_assert!` macro](../../../core/macros/debug-assert-macro.md) in the standard library.

The valid options are:

* `true`: enabled
* `false`: disabled

## overflow-checks

The `overflow-checks` setting controls the [`-C overflow-checks` flag](../../../compiler/command-line-arguments/codegen-options/debug-assertions-and-overflow-checks.md#overflow-checks) which
controls the behavior of [runtime integer overflow](../../../language/statements-and-expressions/expressions/operator-expressions/overflow.md#overflow). When overflow-checks are
enabled, a panic will occur on overflow.

The valid options are:

* `true`: enabled
* `false`: disabled

Source: [`profiles`](https://doc.rust-lang.org/1.100.1/cargo/reference/profiles.html#debug-assertions).
