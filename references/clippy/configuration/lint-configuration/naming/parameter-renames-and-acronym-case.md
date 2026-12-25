# `allow-renamed-params-for` and `upper-case-acronyms-aggressive`

## `allow-renamed-params-for`

List of trait paths to ignore when checking renamed function parameters.

### Example

```toml
allow-renamed-params-for = [ "std::convert::From" ]
```

### Noteworthy

- By default, the following traits are ignored: `From`, `TryFrom`, `FromStr`
- `".."` can be used as part of the list to indicate that the configured values should be appended to the
default configuration of Clippy. By default, any configuration will replace the default value.

**Default Value:** `["core::convert::From", "core::convert::TryFrom", "core::str::FromStr"]`

**Affected lints:**

* [`renamed_function_params`](../../../lint-list/functions-and-closures/renamed-function-params-lint.md)

## `upper-case-acronyms-aggressive`

Enables verbose mode. Triggers if there is more than one uppercase char next to each other

**Default Value:** `false`

**Affected lints:**

* [`upper_case_acronyms`](../../../lint-list/naming/upper-case-acronyms-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#allow-renamed-params-for).
