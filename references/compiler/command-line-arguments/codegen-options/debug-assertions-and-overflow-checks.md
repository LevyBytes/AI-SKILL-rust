# `-C debug-assertions` and `-C overflow-checks`: runtime checks

## debug-assertions

This flag lets you turn `cfg(debug_assertions)` [conditional
compilation](../../../language/conditional-compilation/test-debug-assertions-proc-macro-and-panic.md#debug_assertions) on
or off. It takes one of the following values:

* `y`, `yes`, `on`, `true`, or no value: enable debug-assertions.
* `n`, `no`, `off` or `false`: disable debug-assertions.

If not specified, debug assertions are automatically enabled only if the
[opt-level](opt-level-codegen-units-vectorizing-and-incremental.md#opt-level) is 0.

## overflow-checks

This flag allows you to control the behavior of [runtime integer
overflow](../../../language/statements-and-expressions/expressions/operator-expressions/overflow.md#overflow). When
overflow-checks are enabled, a panic will occur on overflow. This flag takes
one of the following values:

* `y`, `yes`, `on`, `true` or no value: enable overflow checks.
* `n`, `no`, `off` or `false`: disable overflow checks.

If not specified, overflow checks are enabled if
[debug-assertions](#debug-assertions) are enabled, disabled otherwise.

Source: [`codegen-options`](https://doc.rust-lang.org/1.100.1/rustc/codegen-options/index.html#debug-assertions).
