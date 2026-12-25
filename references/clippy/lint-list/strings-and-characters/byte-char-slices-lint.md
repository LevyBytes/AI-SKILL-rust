# `clippy::byte_char_slices` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.81.0.

Message: hard to read byte char slice

## What it does

Checks for hard to read slices of byte characters, that could be more easily expressed as a
byte string.

## Why is this bad?

Potentially makes the string harder to read.

## Example

```rust,ignore
&[b'H', b'e', b'l', b'l', b'o'];
```

Use instead:

```rust,ignore
b"Hello"
```

Source: [`byte_char_slices.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/byte_char_slices.rs#L13).
