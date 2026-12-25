# Allowing `unwrap` and `expect`: in tests, in constants and for chosen types

## `allow-unwrap-in-tests`

Whether `unwrap` should be allowed in test functions or `#[cfg(test)]`

**Default Value:** `false`

**Affected lints:**

* [`unwrap_used`](../../../lint-list/panics-and-error-handling/unwrap-used-lint.md)

## `allow-expect-in-tests`

Whether `expect` should be allowed in test functions or `#[cfg(test)]`

**Default Value:** `false`

**Affected lints:**

* [`expect_used`](../../../lint-list/panics-and-error-handling/expect-used-lint.md)

## `allow-unwrap-in-consts`

Whether `unwrap` should be allowed in code always evaluated at compile time

**Default Value:** `true`

**Affected lints:**

* [`unwrap_used`](../../../lint-list/panics-and-error-handling/unwrap-used-lint.md)

## `allow-expect-in-consts`

Whether `expect` should be allowed in code always evaluated at compile time

**Default Value:** `true`

**Affected lints:**

* [`expect_used`](../../../lint-list/panics-and-error-handling/expect-used-lint.md)

## `allow-unwrap-types`

List of types to allow `unwrap()` and `expect()` on.

### Example

```toml
allow-unwrap-types = [ "std::sync::LockResult" ]
```

**Default Value:** `[]`

**Affected lints:**

* [`expect_used`](../../../lint-list/panics-and-error-handling/expect-used-lint.md)
* [`unwrap_used`](../../../lint-list/panics-and-error-handling/unwrap-used-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#allow-unwrap-in-tests).
