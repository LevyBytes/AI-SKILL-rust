# Test code exemptions: `dbg!`, printing, `panic!`, `vec!` and MSRV checks

## `allow-dbg-in-tests`

Whether `dbg!` should be allowed in test functions or `#[cfg(test)]`

**Default Value:** `false`

**Affected lints:**

* [`dbg_macro`](../../../lint-list/formatting-and-printing/dbg-macro-lint.md)

## `allow-print-in-tests`

Whether print macros (ex. `println!`) should be allowed in test functions or `#[cfg(test)]`

**Default Value:** `false`

**Affected lints:**

* [`print_stderr`](../../../lint-list/formatting-and-printing/print-stderr-lint.md)
* [`print_stdout`](../../../lint-list/formatting-and-printing/print-stdout-lint.md)

## `allow-panic-in-tests`

Whether `panic` should be allowed in test functions or `#[cfg(test)]`

**Default Value:** `false`

**Affected lints:**

* [`panic`](../../../lint-list/panics-and-error-handling/panic-lint.md)

## `allow-useless-vec-in-tests`

Whether `useless_vec` should ignore test functions or `#[cfg(test)]`

**Default Value:** `false`

**Affected lints:**

* [`useless_vec`](../../../lint-list/collections-slices-and-ranges/useless-vec-lint.md)

## `check-incompatible-msrv-in-tests`

Whether to check MSRV compatibility in `#[test]` and `#[cfg(test)]` code.

**Default Value:** `false`

**Affected lints:**

* [`incompatible_msrv`](../../../lint-list/banned-and-newer-apis/incompatible-msrv-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#allow-dbg-in-tests).
