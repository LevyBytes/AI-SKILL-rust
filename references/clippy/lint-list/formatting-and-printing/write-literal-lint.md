# `clippy::write_literal` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: writing a literal with a format string

## What it does

This lint warns about the use of literals as `write!`/`writeln!` args.

## Why is this bad?

Using literals as `writeln!` args is inefficient
(c.f., https://github.com/matthiaskrgr/rust-str-bench) and unnecessary
(i.e., just put the literal in the format string)

## Example

```rust,no_run
# use std::fmt::Write;
# let mut buf = String::new();
writeln!(buf, "{}", "foo");
```

Use instead:

```rust,no_run
# use std::fmt::Write;
# let mut buf = String::new();
writeln!(buf, "foo");
```

Source: [`write/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/write/mod.rs#L151).
