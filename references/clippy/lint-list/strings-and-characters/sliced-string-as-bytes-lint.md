# `clippy::sliced_string_as_bytes` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.86.0.

Message: slicing a string and immediately calling as_bytes is less efficient and can lead to panics

## What it does

Checks for string slices immediately followed by `as_bytes`.

## Why is this bad?

It involves doing an unnecessary UTF-8 alignment check which is less efficient, and can cause a panic.

## Known problems

In some cases, the UTF-8 validation and potential panic from string slicing may be required for
the code's correctness. If you need to ensure the slice boundaries fall on valid UTF-8 character
boundaries, the original form (`s[1..5].as_bytes()`) should be preferred.

## Example

```rust
let s = "Lorem ipsum";
s[1..5].as_bytes();
```

Use instead:

```rust
let s = "Lorem ipsum";
&s.as_bytes()[1..5];
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3666).
