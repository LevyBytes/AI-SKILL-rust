# `clippy::needless_return_with_question_mark` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.73.0.

Message: using a return statement like `return Err(expr)?;` where removing it would suffice

## What it does

Checks for return statements on `Err` paired with the `?` operator.

## Why is this bad?

The `return` is unnecessary.

Returns may be used to add attributes to the return expression. Return
statements with attributes are therefore be accepted by this lint.

## Example

```rust,ignore
fn foo(x: usize) -> Result<(), Box<dyn Error>> {
    if x == 0 {
        return Err(...)?;
    }
    Ok(())
}
```

simplify to

```rust,ignore
fn foo(x: usize) -> Result<(), Box<dyn Error>> {
    if x == 0 {
        Err(...)?;
    }
    Ok(())
}
```

if paired with `try_err`, use instead:

```rust,ignore
fn foo(x: usize) -> Result<(), Box<dyn Error>> {
    if x == 0 {
        return Err(...);
    }
    Ok(())
}
```

Source: [`returns/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/returns/mod.rs#L74).
