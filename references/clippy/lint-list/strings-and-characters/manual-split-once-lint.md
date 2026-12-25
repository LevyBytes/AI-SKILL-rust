# `clippy::manual_split_once` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.57.0.

Message: replace `.splitn(2, pat)` with `.split_once(pat)`

## What it does

Checks for usage of `str::splitn(2, _)`

## Why is this bad?

`split_once` is both clearer in intent and slightly more efficient.

## Example

```rust,ignore
let s = "key=value=add";
let (key, value) = s.splitn(2, '=').next_tuple()?;
let value = s.splitn(2, '=').nth(1)?;

let mut parts = s.splitn(2, '=');
let key = parts.next()?;
let value = parts.next()?;
```

Use instead:

```rust,ignore
let s = "key=value=add";
let (key, value) = s.split_once('=')?;
let value = s.split_once('=')?.1;

let (key, value) = s.split_once('=')?;
```

## Limitations

The multiple statement variant currently only detects `iter.next()?`/`iter.next().unwrap()`
in two separate `let` statements that immediately follow the `splitn()`

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2098).
