# `clippy::large_types_passed_by_value` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.49.0.

Message: functions taking large arguments by value

## What it does

Checks for functions taking arguments by value, where
the argument type is `Copy` and large enough to be worth considering
passing by reference. Does not trigger if the function is being exported,
because that might induce API breakage, if the parameter is declared as mutable,
or if the argument is a `self`.

## Why is this bad?

Arguments passed by value might result in an unnecessary
shallow copy, taking up more space in the stack and requiring a call to
`memcpy`, which can be expensive.

## Example

```rust,no_run
#[derive(Clone, Copy)]
struct TooLarge([u8; 2048]);

fn foo(v: TooLarge) {}
```

Use instead:

```rust,no_run
# #[derive(Clone, Copy)]
# struct TooLarge([u8; 2048]);
fn foo(v: &TooLarge) {}
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)
- [`pass-by-value-size-limit`](../../configuration/lint-configuration/size-and-complexity-limits/passed-value-variant-error-and-include-sizes.md#pass-by-value-size-limit): The minimum size (in bytes) to consider a type for passing by reference instead of by value. (default: `256`)

Source: [`pass_by_ref_or_value.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/pass_by_ref_or_value.rs#L23).
