# `clippy::blocks_in_conditions` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.45.0.

Message: useless or complex blocks that can be eliminated in conditions

## What it does

Checks for `if` and `match` conditions that use blocks containing an
expression, statements or conditions that use closures with blocks.

## Why is this bad?

Style, using blocks in the condition makes it hard to read.

## Examples

```rust,no_run
# fn somefunc() -> bool { true };
if { true } { /* ... */ }

if { let x = somefunc(); x } { /* ... */ }

match { let e = somefunc(); e } {
    // ...
#   _ => {}
}
```

Use instead:

```rust,no_run
# fn somefunc() -> bool { true };
if true { /* ... */ }

let res = { let x = somefunc(); x };
if res { /* ... */ }

let res = { let e = somefunc(); e };
match res {
    // ...
#   _ => {}
}
```

## Past names

- `clippy::block_in_if_condition_expr`
- `clippy::block_in_if_condition_stmt`
- `clippy::blocks_in_if_conditions`

Source: [`blocks_in_conditions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/blocks_in_conditions.rs#L8).
