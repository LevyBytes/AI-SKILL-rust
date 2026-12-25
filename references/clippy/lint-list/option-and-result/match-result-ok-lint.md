# `clippy::match_result_ok` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.57.0.

Message: usage of `ok()` in `let Some(pat)` statements is unnecessary, match on `Ok(pat)` instead

## What it does

Checks for unnecessary `ok()` in `while let`.

## Why is this bad?

Calling `ok()` in `while let` is unnecessary, instead match
on `Ok(pat)`

## Example

```rust,ignore
while let Some(value) = iter.next().ok() {
    vec.push(value)
}

if let Some(value) = iter.next().ok() {
    vec.push(value)
}
```

Use instead:

```rust,ignore
while let Ok(value) = iter.next() {
    vec.push(value)
}

if let Ok(value) = iter.next() {
       vec.push(value)
}
```

## Past names

- `clippy::if_let_some_result`

Source: [`match_result_ok.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/match_result_ok.rs#L9).
