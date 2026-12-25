# Limits on values that move around: argument sizes, `enum-variant-size-threshold`, `large-error-threshold`, `large-error-ignored`, `max-include-file-size` and the `bool` limits

## `pass-by-value-size-limit`

The minimum size (in bytes) to consider a type for passing by reference instead of by value.

**Default Value:** `256`

**Affected lints:**

* [`large_types_passed_by_value`](../../../lint-list/functions-and-closures/large-types-passed-by-value-lint.md)

## `trivial-copy-size-limit`

The maximum size (in bytes) to consider a `Copy` type for passing by value instead of by
reference.

**Default Value:** `target_pointer_width`

**Affected lints:**

* [`trivially_copy_pass_by_ref`](../../../lint-list/functions-and-closures/trivially-copy-pass-by-ref-lint.md)

## `enum-variant-size-threshold`

The maximum size of an enum's variant to avoid box suggestion

**Default Value:** `200`

**Affected lints:**

* [`large_enum_variant`](../../../lint-list/structs-and-enums/large-enum-variant-lint.md)

## `large-error-threshold`

The maximum size of the `Err`-variant in a `Result` returned from a function

**Default Value:** `128`

**Affected lints:**

* [`result_large_err`](../../../lint-list/panics-and-error-handling/result-large-err-lint.md)

## `large-error-ignored`

A list of paths to types that should be ignored as overly large `Err`-variants in a
`Result` returned from a function

**Default Value:** `[]`

**Affected lints:**

* [`result_large_err`](../../../lint-list/panics-and-error-handling/result-large-err-lint.md)

## `max-include-file-size`

The maximum size of a file included via `include_bytes!()` or `include_str!()`, in bytes

**Default Value:** `1000000`

**Affected lints:**

* [`large_include_file`](../../../lint-list/files-paths-and-processes/large-include-file-lint.md)

## `max-fn-params-bools`

The maximum number of bool parameters a function can have.
Use `0` to lint on any function with a bool parameter.

**Default Value:** `3`

**Affected lints:**

* [`fn_params_excessive_bools`](../../../lint-list/functions-and-closures/fn-params-excessive-bools-lint.md)

## `max-struct-bools`

The maximum number of bool fields a struct can have

**Default Value:** `3`

**Affected lints:**

* [`struct_excessive_bools`](../../../lint-list/structs-and-enums/struct-excessive-bools-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#pass-by-value-size-limit).
