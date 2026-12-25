# `clippy::manual_string_new` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.65.0.

Message: empty String is being created manually

## What it does

Checks for usage of `""` to create a `String`, such as `"".to_string()`, `"".to_owned()`,
`String::from("")` and others.

## Why is this bad?

Different ways of creating an empty string makes your code less standardized, which can
be confusing.

## Example

```rust,no_run
let a = "".to_string();
let b: String = "".into();
```

Use instead:

```rust,no_run
let a = String::new();
let b = String::new();
```

Source: [`manual_string_new.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_string_new.rs#L10).
