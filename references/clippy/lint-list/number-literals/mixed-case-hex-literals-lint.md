# `clippy::mixed_case_hex_literals` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: hex literals whose letter digits are not consistently upper- or lowercased

## What it does

Warns on hexadecimal literals with mixed-case letter
digits.

## Why is this bad?

It looks confusing.

## Example

```rust,no_run
# let _ =
0x1a9BAcD
# ;
```

Use instead:

```rust,no_run
# let _ =
0x1A9BACD
# ;
```

Source: [`misc_early/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/misc_early/mod.rs#L38).
