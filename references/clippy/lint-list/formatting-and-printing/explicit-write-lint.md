# `clippy::explicit_write` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: using the `write!()` family of functions instead of the `print!()` family of functions, when using the latter would work

## What it does

Checks for usage of `write!()` / `writeln()!` which can be
replaced with `(e)print!()` / `(e)println!()`

## Why is this bad?

Using `(e)println!` is clearer and more concise

## Example

```rust,no_run
# use std::io::Write;
# let bar = "furchtbar";
writeln!(&mut std::io::stderr(), "foo: {:?}", bar).unwrap();
writeln!(&mut std::io::stdout(), "foo: {:?}", bar).unwrap();
```

Use instead:

```rust,no_run
# use std::io::Write;
# let bar = "furchtbar";
eprintln!("foo: {:?}", bar);
println!("foo: {:?}", bar);
```

Source: [`explicit_write.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/explicit_write.rs#L12).
