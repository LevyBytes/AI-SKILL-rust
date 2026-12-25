# `clippy::or_fun_call` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: pre 1.29.0.

Message: using any `*or` method with a function call, which suggests `*or_else`

## What it does

Checks for calls to `.or(foo(..))`, `.unwrap_or(foo(..))`,
`.or_insert(foo(..))` etc., and suggests to use `.or_else(|| foo(..))`,
`.unwrap_or_else(|| foo(..))`, `.unwrap_or_default()` or `.or_default()`
etc. instead.

## Why is this bad?

The function will always be called. This is only bad if it allocates or
does some non-trivial amount of work.

## Known problems

If the function has side-effects, not calling it will change the
semantic of the program, but you shouldn't rely on that.

The lint also cannot figure out whether the function you call is
actually expensive to call or not.

## Example

```rust,no_run
# let foo = Some(String::new());
foo.unwrap_or(String::from("empty"));
```

Use instead:

```rust,no_run
# let foo = Some(String::new());
foo.unwrap_or_else(|| String::from("empty"));
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3009).
