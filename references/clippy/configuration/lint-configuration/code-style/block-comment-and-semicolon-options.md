# Block options: `lint-commented-code`, `semicolon-inside-block-ignore-singleline` and `semicolon-outside-block-ignore-multiline`

## `lint-commented-code`

Whether collapsible `if` and `else if` chains are linted if they contain comments inside the parts
that would be collapsed.

**Default Value:** `false`

**Affected lints:**

* [`collapsible_else_if`](../../../lint-list/branches-and-returns/collapsible-else-if-lint.md)
* [`collapsible_if`](../../../lint-list/branches-and-returns/collapsible-if-lint.md)

## `semicolon-inside-block-ignore-singleline`

Whether to lint only if it's multiline.

**Default Value:** `false`

**Affected lints:**

* [`semicolon_inside_block`](../../../lint-list/statements-and-bindings/semicolon-inside-block-lint.md)

## `semicolon-outside-block-ignore-multiline`

Whether to lint only if it's singleline.

**Default Value:** `false`

**Affected lints:**

* [`semicolon_outside_block`](../../../lint-list/statements-and-bindings/semicolon-outside-block-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#lint-commented-code).
