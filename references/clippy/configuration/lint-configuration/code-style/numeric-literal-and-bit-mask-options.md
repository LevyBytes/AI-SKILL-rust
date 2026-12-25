# Number options: digit separators, hexadecimal suggestions, float precision and `verbose-bit-mask-threshold`

## `literal-representation-threshold`

The lower bound for linting decimal literals

**Default Value:** `16384`

**Affected lints:**

* [`decimal_literal_representation`](../../../lint-list/number-literals/decimal-literal-representation-lint.md)

## `unreadable-literal-lint-fractions`

Should the fraction of a decimal be linted to include separators.

**Default Value:** `true`

**Affected lints:**

* [`unreadable_literal`](../../../lint-list/number-literals/unreadable-literal-lint.md)

## `const-literal-digits-threshold`

The minimum digits a const float literal must have to supress the `excessive_precicion` lint

**Default Value:** `30`

**Affected lints:**

* [`excessive_precision`](../../../lint-list/floating-point/excessive-precision-lint.md)

## `verbose-bit-mask-threshold`

The maximum allowed size of a bit mask before suggesting to use 'trailing_zeros'

**Default Value:** `1`

**Affected lints:**

* [`verbose_bit_mask`](../../../lint-list/arithmetic-and-bits/verbose-bit-mask-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#literal-representation-threshold).
