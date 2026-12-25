# `clippy::exit` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.41.0.

Message: detects `std::process::exit` calls outside of `main`

## What it does

Detects calls to the `exit()` function that are not in the `main` function. Calls to `exit()`
immediately terminate the program.

## Why restrict this?

`exit()` immediately terminates the program with no information other than an exit code.
This provides no means to troubleshoot a problem, and may be an unexpected side effect.

Codebases may use this lint to require that all exits are performed either by panicking
(which produces a message, a code location, and optionally a backtrace)
or by calling `exit()` from `main()` (which is a single place to look).

## Good example

```rust,no_run
fn main() {
    std::process::exit(0);
}
```

## Bad example

```rust,no_run
fn main() {
    other_function();
}

fn other_function() {
    std::process::exit(0);
}
```

Use instead:

```rust,ignore
// To provide a stacktrace and additional information
panic!("message");

// or a main method with a return
fn main() -> Result<(), i32> {
    Ok(())
}
```

Source: [`exit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/exit.rs#L6).
