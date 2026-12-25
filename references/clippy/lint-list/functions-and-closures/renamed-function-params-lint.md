# `clippy::renamed_function_params` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.80.0.

Message: renamed function parameters in trait implementation

## What it does

Lints when the name of function parameters from trait impl is
different than its default implementation.

## Why restrict this?

Using the default name for parameters of a trait method is more consistent.

## Example

```rust
struct A(u32);

impl PartialEq for A {
    fn eq(&self, b: &Self) -> bool {
        self.0 == b.0
    }
}
```

Use instead:

```rust
struct A(u32);

impl PartialEq for A {
    fn eq(&self, other: &Self) -> bool {
        self.0 == other.0
    }
}
```

## Configuration

- [`allow-renamed-params-for`](../../configuration/lint-configuration/naming/parameter-renames-and-acronym-case.md#allow-renamed-params-for): List of trait paths to ignore when checking renamed function parameters. (default: `["core::convert::From", "core::convert::TryFrom", "core::str::FromStr"]`)

Source: [`functions/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/functions/mod.rs#L303).
