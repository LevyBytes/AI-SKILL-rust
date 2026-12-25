# Options for single names: the short identifier options, `disallowed-names` and `allowed-scripts`

## `min-ident-chars-threshold`

Minimum chars an ident can have, anything below or equal to this will be linted.

**Default Value:** `1`

**Affected lints:**

* [`min_ident_chars`](../../../lint-list/naming/min-ident-chars-lint.md)

## `allowed-idents-below-min-chars`

Allowed names below the minimum allowed characters. The value `".."` can be used as part of
the list to indicate that the configured values should be appended to the default
configuration of Clippy. By default, any configuration will replace the default value.

**Default Value:** `["i", "j", "x", "y", "z", "w", "n"]`

**Affected lints:**

* [`min_ident_chars`](../../../lint-list/naming/min-ident-chars-lint.md)

## `min-ident-chars-lint-trait-impl`

Whether to lint idents that have too few chars even when following trait declaration.

**Default Value:** `false`

**Affected lints:**

* [`min_ident_chars`](../../../lint-list/naming/min-ident-chars-lint.md)

## `single-char-binding-names-threshold`

The maximum number of single char bindings a scope may have

**Default Value:** `4`

**Affected lints:**

* [`many_single_char_names`](../../../lint-list/naming/many-single-char-names-lint.md)

## `disallowed-names`

The list of disallowed names to lint about. NB: `bar` is not here since it has legitimate uses. The value
`".."` can be used as part of the list to indicate that the configured values should be appended to the
default configuration of Clippy. By default, any configuration will replace the default value.

**Default Value:** `["foo", "baz", "quux"]`

**Affected lints:**

* [`disallowed_names`](../../../lint-list/naming/disallowed-names-lint.md)

## `allowed-scripts`

The list of unicode scripts allowed to be used in the scope.

**Default Value:** `["Latin"]`

**Affected lints:**

* [`disallowed_script_idents`](../../../lint-list/naming/disallowed-script-idents-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#min-ident-chars-threshold).
