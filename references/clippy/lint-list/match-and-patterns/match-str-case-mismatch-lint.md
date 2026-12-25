# `clippy::match_str_case_mismatch` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.58.0.

Message: creation of a case altering match expression with non-compliant arms

## What it does

Checks for `match` expressions modifying the case of a string with non-compliant arms

## Why is this bad?

The arm is unreachable, which is likely a mistake

## Example

```rust,no_run
# let text = "Foo";
match &*text.to_ascii_lowercase() {
    "foo" => {},
    "Bar" => {},
    _ => {},
}
```

Use instead:

```rust,no_run
# let text = "Foo";
match &*text.to_ascii_lowercase() {
    "foo" => {},
    "bar" => {},
    _ => {},
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L499).
