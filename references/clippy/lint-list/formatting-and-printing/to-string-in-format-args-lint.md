# `clippy::to_string_in_format_args` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.58.0.

Message: `to_string` applied to a type that implements `Display` in format args

## What it does

Checks for [`ToString::to_string`](../../../alloc/string/to-string-trait.md#to_string)
applied to a type that implements [`Display`](../../../core/fmt/display-trait.md)
in a macro that does formatting.

## Why is this bad?

Since the type implements `Display`, the use of `to_string` is
unnecessary.

## Example

```rust,no_run
# use std::panic::Location;
println!("error: something failed at {}", Location::caller().to_string());
```

Use instead:

```rust,no_run
# use std::panic::Location;
println!("error: something failed at {}", Location::caller());
```

Source: [`format_args.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/format_args.rs#L89).
