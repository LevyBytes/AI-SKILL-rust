# `clippy::string_lit_chars_any` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.73.0.

Message: checks for `<string_lit>.chars().any(|i| i == c)`

## What it does

Checks for `<string_lit>.chars().any(|i| i == c)`.

## Why is this bad?

It's significantly slower than using a pattern instead, like
`matches!(c, '\\' | '.' | '+')`.

Despite this being faster, this is not `perf` as this is pretty common, and is a rather nice
way to check if a `char` is any in a set. In any case, this `restriction` lint is available
for situations where that additional performance is absolutely necessary.

## Example

```rust,no_run
# let c = 'c';
"\\.+*?()|[]{}^$#&-~".chars().any(|x| x == c);
```

Use instead:

```rust,no_run
# let c = 'c';
matches!(c, '\\' | '.' | '+' | '*' | '(' | ')' | '|' | '[' | ']' | '{' | '}' | '^' | '$' | '#' | '&' | '-' | '~');
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3836).
