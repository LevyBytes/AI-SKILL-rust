# Limits on functions and types: arguments, lines, cognitive complexity, nesting, `type-complexity-threshold` and `max-trait-bounds`

## `too-many-arguments-threshold`

The maximum number of argument a function or method can have

**Default Value:** `7`

**Affected lints:**

* [`too_many_arguments`](../../../lint-list/functions-and-closures/too-many-arguments-lint.md)

## `too-many-lines-threshold`

The maximum number of lines a function or method can have

**Default Value:** `100`

**Affected lints:**

* [`too_many_lines`](../../../lint-list/functions-and-closures/too-many-lines-lint.md)

## `cognitive-complexity-threshold`

The maximum cognitive complexity a function can have

**Default Value:** `25`

**Affected lints:**

* [`cognitive_complexity`](../../../lint-list/functions-and-closures/cognitive-complexity-lint.md)

## `excessive-nesting-threshold`

The maximum amount of nesting a block can reside in

**Default Value:** `0`

**Affected lints:**

* [`excessive_nesting`](../../../lint-list/branches-and-returns/excessive-nesting-lint.md)

## `type-complexity-threshold`

The maximum complexity a type can have

**Default Value:** `250`

**Affected lints:**

* [`type_complexity`](../../../lint-list/structs-and-enums/type-complexity-lint.md)

## `max-trait-bounds`

The maximum number of bounds a trait can have to be linted

**Default Value:** `3`

**Affected lints:**

* [`type_repetition_in_bounds`](../../../lint-list/generics-and-lifetimes/type-repetition-in-bounds-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#too-many-arguments-threshold).
