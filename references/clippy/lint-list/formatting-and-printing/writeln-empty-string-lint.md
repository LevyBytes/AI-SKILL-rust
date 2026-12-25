# `clippy::writeln_empty_string` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `writeln!(buf, "")` with an empty string

## What it does

This lint warns when you use `writeln!(buf, "")` to
print a newline.

## Why is this bad?

You should use `writeln!(buf)`, which is simpler.

## Example

```rust,no_run
# use std::fmt::Write;
# let mut buf = String::new();
writeln!(buf, "");
```

Use instead:

```rust,no_run
# use std::fmt::Write;
# let mut buf = String::new();
writeln!(buf);
```

Source: [`write/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/write/mod.rs#L210).
