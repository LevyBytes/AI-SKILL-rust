# Missing documentation: `missing-docs-in-crate-items`, `missing-docs-allow-unused` and `check-private-items`

## `missing-docs-in-crate-items`

Whether to **only** check for missing documentation in items visible within the current
crate. For example, `pub(crate)` items.

**Default Value:** `false`

**Affected lints:**

* [`missing_docs_in_private_items`](../../../lint-list/doc-comments/missing-docs-in-private-items-lint.md)

## `missing-docs-allow-unused`

Whether to allow fields starting with an underscore to skip documentation requirements

**Default Value:** `false`

**Affected lints:**

* [`missing_docs_in_private_items`](../../../lint-list/doc-comments/missing-docs-in-private-items-lint.md)

## `check-private-items`

Whether to also run the listed lints on private items.

**Default Value:** `false`

**Affected lints:**

* [`missing_errors_doc`](../../../lint-list/doc-comments/missing-errors-doc-lint.md)
* [`missing_panics_doc`](../../../lint-list/doc-comments/missing-panics-doc-lint.md)
* [`missing_safety_doc`](../../../lint-list/doc-comments/missing-safety-doc-lint.md)
* [`unnecessary_safety_doc`](../../../lint-list/doc-comments/unnecessary-safety-doc-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#missing-docs-in-crate-items).
