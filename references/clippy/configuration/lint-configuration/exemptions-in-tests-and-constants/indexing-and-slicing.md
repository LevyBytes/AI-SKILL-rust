# `allow-indexing-slicing-in-tests` and `suppress-restriction-lint-in-const`

## `allow-indexing-slicing-in-tests`

Whether `indexing_slicing` should be allowed in test functions or `#[cfg(test)]`

**Default Value:** `false`

**Affected lints:**

* [`indexing_slicing`](../../../lint-list/collections-slices-and-ranges/indexing-slicing-lint.md)

## `suppress-restriction-lint-in-const`

Whether to suppress a restriction lint in constant code. In same
cases the restructured operation might not be unavoidable, as the
suggested counterparts are unavailable in constant code. This
configuration will cause restriction lints to trigger even
if no suggestion can be made.

**Default Value:** `false`

**Affected lints:**

* [`indexing_slicing`](../../../lint-list/collections-slices-and-ranges/indexing-slicing-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#allow-indexing-slicing-in-tests).
