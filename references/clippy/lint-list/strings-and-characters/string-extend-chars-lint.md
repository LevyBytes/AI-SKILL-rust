# `clippy::string_extend_chars` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `x.extend(s.chars())` where s is a `&str` or `String`

## What it does

Checks for the use of `.extend(s.chars())` where s is a
`&str` or `String`.

## Why is this bad?

`.push_str(s)` is clearer

## Example

```rust,no_run
let abc = "abc";
let def = String::from("def");
let mut s = String::new();
s.extend(abc.chars());
s.extend(def.chars());
```

The correct use would be:

```rust,no_run
let abc = "abc";
let def = String::from("def");
let mut s = String::new();
s.push_str(abc);
s.push_str(&def);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3784).
