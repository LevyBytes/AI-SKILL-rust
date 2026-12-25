# `clippy::char_lit_as_u8` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: casting a character literal to `u8` truncates

## What it does

Checks for expressions where a character literal is cast
to `u8` and suggests using a byte literal instead.

## Why is this bad?

In general, casting values to smaller types is
error-prone and should be avoided where possible. In the particular case of
converting a character literal to `u8`, it is easy to avoid by just using a
byte literal instead. As an added bonus, `b'a'` is also slightly shorter
than `'a' as u8`.

## Example

```rust,ignore
'x' as u8
```

A better version, using the byte literal:

```rust,ignore
b'x'
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L488).
