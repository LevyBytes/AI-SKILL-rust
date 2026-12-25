# Arithmetic options: `arithmetic-side-effects-allowed`, its `-binary` and `-unary` forms and `allow-comparison-to-zero`

## `arithmetic-side-effects-allowed`

Suppress checking of the passed type names in all types of operations.

If a specific operation is desired, consider using `arithmetic_side_effects_allowed_binary` or `arithmetic_side_effects_allowed_unary` instead.

### Example

```toml
arithmetic-side-effects-allowed = ["SomeType", "AnotherType"]
```

### Noteworthy

A type, say `SomeType`, listed in this configuration has the same behavior of
`["SomeType" , "*"], ["*", "SomeType"]` in `arithmetic_side_effects_allowed_binary`.

**Default Value:** `[]`

**Affected lints:**

* [`arithmetic_side_effects`](../../lint-list/arithmetic-and-bits/arithmetic-side-effects-lint.md)

## `arithmetic-side-effects-allowed-binary`

Suppress checking of the passed type pair names in binary operations like addition or
multiplication.

Supports the "*" wildcard to indicate that a certain type won't trigger the lint regardless
of the involved counterpart. For example, `["SomeType", "*"]` or `["*", "AnotherType"]`.

Pairs are asymmetric, which means that `["SomeType", "AnotherType"]` is not the same as
`["AnotherType", "SomeType"]`.

### Example

```toml
arithmetic-side-effects-allowed-binary = [["SomeType" , "f32"], ["AnotherType", "*"]]
```

**Default Value:** `[]`

**Affected lints:**

* [`arithmetic_side_effects`](../../lint-list/arithmetic-and-bits/arithmetic-side-effects-lint.md)

## `arithmetic-side-effects-allowed-unary`

Suppress checking of the passed type names in unary operations like "negation" (`-`).

### Example

```toml
arithmetic-side-effects-allowed-unary = ["SomeType", "AnotherType"]
```

**Default Value:** `[]`

**Affected lints:**

* [`arithmetic_side_effects`](../../lint-list/arithmetic-and-bits/arithmetic-side-effects-lint.md)

## `allow-comparison-to-zero`

Don't lint when comparing the result of a modulo operation to zero.

**Default Value:** `true`

**Affected lints:**

* [`modulo_arithmetic`](../../lint-list/arithmetic-and-bits/modulo-arithmetic-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#arithmetic-side-effects-allowed).
