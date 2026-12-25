# `clippy::unused_format_specs` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.66.0.

Message: use of a format specifier that has no effect

## What it does

Detects [formatting parameters](../../../alloc/fmt/width-fill-and-alignment.md#formatting-parameters) that have no effect on the output of
`format!()`, `println!()` or similar macros.

This includes:

- Format specifiers on `format_args!()` (width, precision have no effect)
- Format width too small for the format trait (e.g. `{:#02x}` outputs "0x1"
  so width 2 has no effect; minimum is 4 for alternate hex/octal/binary)

## Why is this bad?

Shorter format specifiers are easier to read, it may also indicate that
an expected formatting operation such as adding padding isn't happening.

## Example

```rust,no_run
println!("{:.}", 1.0);

println!("not padded: {:5}", format_args!("..."));

// width 2 has no effect for alternate hex (outputs "0x1")
format!("{:#02x}", 1_u8);
```

Use instead:

```rust,no_run
println!("{}", 1.0);

println!("not padded: {}", format_args!("..."));
// OR
println!("padded: {:5}", format!("..."));

format!("{:#04x}", 1_u8);  // width 4 for two-digit zero-padded hex
```

Source: [`format_args.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/format_args.rs#L236).
