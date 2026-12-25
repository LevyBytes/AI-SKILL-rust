# `clippy::string_from_utf8_as_bytes` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.50.0.

Message: casting string slices to byte slices and back

## What it does

Check if the string is transformed to byte array and casted back to string.

## Why is this bad?

It's unnecessary, the string can be used directly.

## Example

```rust,no_run
std::str::from_utf8(&"Hello World!".as_bytes()[6..11]).unwrap();
```

Use instead:

```rust,no_run
&"Hello World!"[6..11];
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3814).
