# Options for names that repeat their surroundings: `allow-exact-repetitions`, `allowed-prefixes`, `allow-private-module-inception`, `enum-variant-name-threshold` and `struct-field-name-threshold`

## `allow-exact-repetitions`

Whether an item should be allowed to have the same name as its containing module

**Default Value:** `true`

**Affected lints:**

* [`module_name_repetitions`](../../../lint-list/naming/module-name-repetitions-lint.md)

## `allowed-prefixes`

List of prefixes to allow when determining whether an item's name ends with the module's name.
If the rest of an item's name is an allowed prefix (e.g. item `ToFoo` or `to_foo` in module `foo`),
then don't emit a warning.

### Example

```toml
allowed-prefixes = [ "to", "from" ]
```

### Noteworthy

- By default, the following prefixes are allowed: `to`, `as`, `into`, `from`, `try_into` and `try_from`
- PascalCase variant is included automatically for each snake_case variant (e.g. if `try_into` is included,
  `TryInto` will also be included)
- Use `".."` as part of the list to indicate that the configured values should be appended to the
default configuration of Clippy. By default, any configuration will replace the default value

**Default Value:** `["to", "as", "into", "from", "try_into", "try_from"]`

**Affected lints:**

* [`module_name_repetitions`](../../../lint-list/naming/module-name-repetitions-lint.md)

## `allow-private-module-inception`

Whether to allow module inception if it's not public.

**Default Value:** `false`

**Affected lints:**

* [`module_inception`](../../../lint-list/imports-modules-and-visibility/module-inception-lint.md)

## `enum-variant-name-threshold`

The minimum number of enum variants for the lints about variant names to trigger

**Default Value:** `3`

**Affected lints:**

* [`enum_variant_names`](../../../lint-list/naming/enum-variant-names-lint.md)

## `struct-field-name-threshold`

The minimum number of struct fields for the lints about field names to trigger

**Default Value:** `3`

**Affected lints:**

* [`struct_field_names`](../../../lint-list/naming/struct-field-names-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#allow-exact-repetitions).
