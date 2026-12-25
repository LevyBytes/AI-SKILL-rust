# Options for literals in macros: `allow-mixed-uninlined-format-args`, `allow-one-hash-in-raw-strings` and `standard-macro-braces`

## `allow-mixed-uninlined-format-args`

Whether to allow mixed uninlined format args, e.g. `format!("{} {}", a, foo.bar)`

**Default Value:** `true`

**Affected lints:**

* [`uninlined_format_args`](../../../lint-list/formatting-and-printing/uninlined-format-args-lint.md)

## `allow-one-hash-in-raw-strings`

Whether to allow `r#""#` when `r""` can be used

**Default Value:** `false`

**Affected lints:**

* [`needless_raw_string_hashes`](../../../lint-list/strings-and-characters/needless-raw-string-hashes-lint.md)

## `standard-macro-braces`

Enforce the named macros always use the braces specified.

A `MacroMatcher` can be added like so `{ name = "macro_name", brace = "(" }`. If the macro
could be used with a full path two `MacroMatcher`s have to be added one with the full path
`crate_name::macro_name` and one with just the macro name.

**Default Value:** `[]`

**Affected lints:**

* [`nonstandard_macro_braces`](../../../lint-list/attributes-and-macros/nonstandard-macro-braces-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#allow-mixed-uninlined-format-args).
