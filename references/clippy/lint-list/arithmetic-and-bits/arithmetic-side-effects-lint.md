# `clippy::arithmetic_side_effects` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.64.0.

Message: any arithmetic expression that can cause side effects like overflows or panics

## What it does

Checks any kind of arithmetic operation of any type.

Operators like `+`, `-`, `*` or `<<` are usually capable of overflowing according to the [Rust
Reference](../../../language/statements-and-expressions/expressions/operator-expressions/overflow.md#overflow),
or can panic (`/`, `%`).

Known safe built-in types like `Wrapping` or `Saturating`, floats, operations in constant
environments, allowed types and non-constant operations that won't overflow are ignored.

## Why restrict this?

For integers, overflow will trigger a panic in debug builds or wrap the result in
release mode; division by zero will cause a panic in either mode. As a result, it is
desirable to explicitly call checked, wrapping or saturating arithmetic methods.

### Example

```rust,no_run
// `n` can be any number, including `i32::MAX`.
fn foo(n: i32) -> i32 {
    n + 1
}
```

Third-party types can also overflow or present unwanted side-effects.

### Example

```ignore,rust
use rust_decimal::Decimal;
let _n = Decimal::MAX + Decimal::MAX;
```

## Past names

- `clippy::integer_arithmetic`

## Configuration

- [`arithmetic-side-effects-allowed`](../../configuration/lint-configuration/arithmetic-and-comparison-to-zero-options.md#arithmetic-side-effects-allowed): Suppress checking of the passed type names in all types of operations. (default: `[]`)
- [`arithmetic-side-effects-allowed-binary`](../../configuration/lint-configuration/arithmetic-and-comparison-to-zero-options.md#arithmetic-side-effects-allowed-binary): Suppress checking of the passed type pair names in binary operations like addition or multiplication. (default: `[]`)
- [`arithmetic-side-effects-allowed-unary`](../../configuration/lint-configuration/arithmetic-and-comparison-to-zero-options.md#arithmetic-side-effects-allowed-unary): Suppress checking of the passed type names in unary operations like "negation" (`-`). (default: `[]`)

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L69).
