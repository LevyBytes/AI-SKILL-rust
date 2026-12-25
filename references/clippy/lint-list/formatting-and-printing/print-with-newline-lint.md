# `clippy::print_with_newline` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `print!()` with a format string that ends in a single newline

## What it does

This lint warns when you use `print!()` with a format
string that ends in a newline.

## Why is this bad?

You should use `println!()` instead, which appends the
newline.

## Example

```rust,no_run
# let name = "World";
print!("Hello {}!\n", name);
```

use println!() instead

```rust,no_run
# let name = "World";
println!("Hello {}!", name);
```

Source: [`write/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/write/mod.rs#L80).
