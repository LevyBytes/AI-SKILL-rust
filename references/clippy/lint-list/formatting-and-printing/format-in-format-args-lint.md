# `clippy::format_in_format_args` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.58.0.

Message: `format!` used in a macro that does formatting

## What it does

Detects `format!` within the arguments of another macro that does
formatting such as `format!` itself, `write!` or `println!`. Suggests
inlining the `format!` call.

## Why is this bad?

The recommended code is both shorter and avoids a temporary allocation.

## Example

```rust,no_run
# use std::panic::Location;
println!("error: {}", format!("something failed at {}", Location::caller()));
```

Use instead:

```rust,no_run
# use std::panic::Location;
println!("error: something failed at {}", Location::caller());
```

Source: [`format_args.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/format_args.rs#L36).
