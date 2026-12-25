# `clippy::print_literal` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: printing a literal with a format string

## What it does

This lint warns about the use of literals as `print!`/`println!` args.

## Why is this bad?

Using literals as `println!` args is inefficient
(c.f., https://github.com/matthiaskrgr/rust-str-bench) and unnecessary
(i.e., just put the literal in the format string)

## Example

```rust,no_run
println!("{}", "foo");
```

use the literal without formatting:

```rust,no_run
println!("foo");
```

Source: [`write/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/write/mod.rs#L13).
