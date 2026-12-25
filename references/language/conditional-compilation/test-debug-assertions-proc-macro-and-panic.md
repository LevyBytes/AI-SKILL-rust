# `test`, `debug_assertions`, `proc_macro` and `panic`

## `test`

r[cfg.test]

Enabled when compiling the test harness. Done with `rustc` by using the [`--test`](../../compiler/command-line-arguments/test-harness.md#--test-build-a-test-harness) flag. See [Testing](../attributes/testing/the-test-attribute.md) for more on testing support.

## `debug_assertions`

r[cfg.debug_assertions]

Enabled by default when compiling without optimizations. This can be used to enable extra debugging code in development but not in production.  For example, it controls the behavior of the standard library's [`debug_assert!`](../../core/macros/debug-assert-macro.md) macro.

## `proc_macro`

r[cfg.proc_macro]

Set when the crate being compiled is being compiled with the `proc_macro` [crate type](../crate-types-and-linkage.md).

## `panic`

r[cfg.panic]

r[cfg.panic.def]
Key-value option set depending on the [panic strategy](../panic/panic-and-panic-strategy.md#panic-strategy). Note that more values may be added in the future.

r[cfg.panic.values]
Example values:

* `"abort"`
* `"unwind"`

Source: [`conditional-compilation`](https://doc.rust-lang.org/1.100.1/reference/conditional-compilation.html#test).
