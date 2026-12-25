# `clippy::derivable_impls` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.57.0.

Message: manual implementation of the `Default` trait which is equal to a derive

## What it does

Detects manual `std::default::Default` implementations that are identical to a derived implementation.

## Why is this bad?

It is less concise.

## Example

```rust,no_run
struct Foo {
    bar: bool
}

impl Default for Foo {
    fn default() -> Self {
        Self {
            bar: false
        }
    }
}
```

Use instead:

```rust,no_run
#[derive(Default)]
struct Foo {
    bar: bool
}
```

## Known problems

Derive macros [sometimes use incorrect bounds](https://github.com/rust-lang/rust/issues/26925)
in generic types and the user defined `impl` may be more generalized or
specialized than what derive will produce. This lint can't detect the manual `impl`
has exactly equal bounds, and therefore this lint is disabled for types with
generic parameters.

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`derivable_impls.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/derivable_impls.rs#L16).
