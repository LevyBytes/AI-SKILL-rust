# `disallowed-methods`, `disallowed-types`, `disallowed-macros` and `disallowed-fields`

## `disallowed-methods`

The list of disallowed methods, written as fully qualified paths.

**Fields:**

- `path` (required): the fully qualified path to the method that should be disallowed
- `reason` (optional): explanation why this method is disallowed
- `replacement` (optional): suggested alternative method
- `allow-invalid` (optional, `false` by default): when set to `true`, it will ignore this entry
  if the path doesn't exist, instead of emitting an error

**Default Value:** `[]`

**Affected lints:**

* [`disallowed_methods`](../../lint-list/banned-and-newer-apis/disallowed-methods-lint.md)

## `disallowed-types`

The list of disallowed types, written as fully qualified paths.

**Fields:**

- `path` (required): the fully qualified path to the type that should be disallowed
- `reason` (optional): explanation why this type is disallowed
- `replacement` (optional): suggested alternative type
- `allow-invalid` (optional, `false` by default): when set to `true`, it will ignore this entry
  if the path doesn't exist, instead of emitting an error

**Default Value:** `[]`

**Affected lints:**

* [`disallowed_types`](../../lint-list/banned-and-newer-apis/disallowed-types-lint.md)

## `disallowed-macros`

The list of disallowed macros, written as fully qualified paths.

**Fields:**

- `path` (required): the fully qualified path to the macro that should be disallowed
- `reason` (optional): explanation why this macro is disallowed
- `replacement` (optional): suggested alternative macro
- `allow-invalid` (optional, `false` by default): when set to `true`, it will ignore this entry
  if the path doesn't exist, instead of emitting an error

**Default Value:** `[]`

**Affected lints:**

* [`disallowed_macros`](../../lint-list/banned-and-newer-apis/disallowed-macros-lint.md)

## `disallowed-fields`

The list of disallowed fields, written as fully qualified paths.

**Fields:**

- `path` (required): the fully qualified path to the field that should be disallowed
- `reason` (optional): explanation why this field is disallowed
- `replacement` (optional): suggested alternative method
- `allow-invalid` (optional, `false` by default): when set to `true`, it will ignore this entry
  if the path doesn't exist, instead of emitting an error

**Default Value:** `[]`

**Affected lints:**

* [`disallowed_fields`](../../lint-list/banned-and-newer-apis/disallowed-fields-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#disallowed-methods).
