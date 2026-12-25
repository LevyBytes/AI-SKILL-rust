# `clippy::literal_string_with_formatting_args` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.85.0.

Message: Checks if string literals have formatting arguments

## What it does

Checks if string literals have formatting arguments outside of macros
using them (like `format!`).

## Why is this bad?

It will likely not generate the expected content.

## Example

```rust,no_run
let x: Option<usize> = None;
let y = "hello";
x.expect("{y:?}");
```

Use instead:

```rust,no_run
let x: Option<usize> = None;
let y = "hello";
x.expect(&format!("{y:?}"));
```

Source: [`literal_string_with_formatting_args.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/literal_string_with_formatting_args.rs#L12).
