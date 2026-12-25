# `clippy::from_str_radix_10` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.52.0.

Message: from_str_radix with radix 10

## What it does

Checks for function invocations of the form `primitive::from_str_radix(s, 10)`

## Why is this bad?

This specific common use case can be rewritten as `s.parse::<primitive>()`
(and in most cases, the turbofish can be removed), which reduces code length
and complexity.

## Known problems

This lint may suggest using `(&<expression>).parse()` instead of `<expression>.parse()`
directly in some cases, which is correct but adds unnecessary complexity to the code.

## Example

```rust,ignore
let input: &str = get_input();
let num = u16::from_str_radix(input, 10)?;
```

Use instead:

```rust,ignore
let input: &str = get_input();
let num: u16 = input.parse()?;
```

Source: [`from_str_radix_10.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/from_str_radix_10.rs#L11).
