# `clippy::write_with_newline` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `write!()` with a format string that ends in a single newline

## What it does

This lint warns when you use `write!()` with a format
string that
ends in a newline.

## Why is this bad?

You should use `writeln!()` instead, which appends the
newline.

## Example

```rust,no_run
# use std::fmt::Write;
# let mut buf = String::new();
# let name = "World";
write!(buf, "Hello {}!\n", name);
```

Use instead:

```rust,no_run
# use std::fmt::Write;
# let mut buf = String::new();
# let name = "World";
writeln!(buf, "Hello {}!", name);
```

Source: [`write/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/write/mod.rs#L179).
