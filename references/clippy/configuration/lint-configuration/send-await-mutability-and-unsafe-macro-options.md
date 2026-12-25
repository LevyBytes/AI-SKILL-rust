# Options about threads, `await` and unsafe code: `await-holding-invalid-types`, `enable-raw-pointer-heuristic-for-send`, `ignore-interior-mutability` and `warn-unsafe-macro-metavars-in-private-macros`

## `await-holding-invalid-types`

The list of types which may not be held across an await point.

**Default Value:** `[]`

**Affected lints:**

* [`await_holding_invalid_type`](../../lint-list/concurrency-and-async/await-holding-invalid-type-lint.md)

## `enable-raw-pointer-heuristic-for-send`

Whether to apply the raw pointer heuristic to determine if a type is `Send`.

**Default Value:** `true`

**Affected lints:**

* [`non_send_fields_in_send_ty`](../../lint-list/concurrency-and-async/non-send-fields-in-send-ty-lint.md)

## `ignore-interior-mutability`

A list of paths to types that should be treated as if they do not contain interior mutability

**Default Value:** `["bytes::Bytes"]`

**Affected lints:**

* [`borrow_interior_mutable_const`](../../lint-list/constants-and-statics/borrow-interior-mutable-const-lint.md)
* [`declare_interior_mutable_const`](../../lint-list/constants-and-statics/declare-interior-mutable-const-lint.md)
* [`ifs_same_cond`](../../lint-list/branches-and-returns/ifs-same-cond-lint.md)
* [`mutable_key_type`](../../lint-list/collections-slices-and-ranges/mutable-key-type-lint.md)

## `warn-unsafe-macro-metavars-in-private-macros`

Whether to also emit warnings for unsafe blocks with metavariable expansions in **private** macros.

**Default Value:** `false`

**Affected lints:**

* [`macro_metavars_in_unsafe`](../../lint-list/unsafe-code-and-raw-pointers/macro-metavars-in-unsafe-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#await-holding-invalid-types).
