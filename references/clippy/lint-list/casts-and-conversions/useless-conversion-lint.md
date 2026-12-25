# `clippy::useless_conversion` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.45.0.

Message: calls to `Into`, `TryInto`, `From`, `TryFrom`, or `IntoIterator` which perform useless conversions to the same type

## What it does

Checks for `Into`, `TryInto`, `From`, `TryFrom`, or `IntoIterator` calls
which uselessly convert to the same type.

## Why is this bad?

Redundant code.

## Example

```rust,no_run
// format!() returns a `String`
let s: String = format!("hello").into();
```

Use instead:

```rust,no_run
let s: String = format!("hello");
```

## Past names

- `clippy::identity_conversion`

Source: [`useless_conversion.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/useless_conversion.rs#L20).
