# `clippy::map_unwrap_or` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.45.0.

Message: using `.map(f).unwrap_or(a)`, `map(f).unwrap_or_default()` or `.map(f).unwrap_or_else(func)`, which are more succinctly expressed as `map_or(a, f)`, `map_or_default(f)` or `map_or_else(a, f)`

## What it does

Checks the usage of `map(_).unwrap_or(_)`, `map(_).unwrap_or_default()`
or `map(_).unwrap_or_else(_)` for `Option` and `Result` types.

## Why is this bad?

Readability, these can be written more concisely (resp.) as
`map_or(_, _)`, `map_or_default(_)` or `map_or_else(_, _)`.

## Known problems

The order of the arguments is not in execution order

## Examples

```rust,no_run
# let option = Some(1);
# let result: Result<usize, ()> = Ok(1);
# fn some_function(foo: ()) -> usize { 1 }
option.map(|a| a + 1).unwrap_or(0);
option.map(|a| a > 10).unwrap_or(false);
result.map(|a| vec![a]).unwrap_or_default();
result.map(|a| a + 1).unwrap_or_else(some_function);
```

Use instead:

```rust,no_run
# let option = Some(1);
# let result: Result<usize, ()> = Ok(1);
# fn some_function(foo: ()) -> usize { 1 }
option.map_or(0, |a| a + 1);
option.is_some_and(|a| a > 10);
result.map_or_default(|a| vec![a]);
result.map_or_else(some_function, |a| a + 1);
```

## Past names

- `clippy::option_map_unwrap_or`
- `clippy::option_map_unwrap_or_else`
- `clippy::result_map_unwrap_or_else`

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2444).
