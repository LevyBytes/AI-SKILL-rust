# `clippy::suspicious_command_arg_space` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.69.0.

Message: single command line argument that looks like it should be multiple arguments

## What it does

Checks for `Command::arg()` invocations that look like they
should be multiple arguments instead, such as `arg("-t ext2")`.

## Why is this bad?

`Command::arg()` does not split arguments by space. An argument like `arg("-t ext2")`
will be passed as a single argument to the command,
which is likely not what was intended.

## Example

```rust,no_run
std::process::Command::new("echo").arg("-n hello").spawn().unwrap();
```

Use instead:

```rust,no_run
std::process::Command::new("echo").args(["-n", "hello"]).spawn().unwrap();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3864).
