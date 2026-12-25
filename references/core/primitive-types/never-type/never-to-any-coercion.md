# Primitive type `never`: coercion of `!` to any type

## Never-to-any coercion

The never type can be coerced to any type:

```rust
fn nyaa<T>(x: !) -> T {
    x // there is an implicit ! -> T coercion here
}
```

This is sound because a value of type `!` can never exist, and any coercion of such a value will
never actually execute.

This is useful when an `if` branch or `match` arm returns early (or panics, or falls into an
infinite loop, etc.).

```rust
fn mrrrow(option: Option<u32>) {
    let value = match option {
        // `x` has type `u32`
        Some(x) => x,
        // `return` has type `!`, which is then coerced to `u32`,
        // allowing the `match` to pass type checking.
        None => return,
    };
    // ...
#   _ = value;
}

fn miau(fallible: impl Fn() -> Result<i64, u32>) -> i64 {
    loop {
        let err = match fallible() {
             Ok(res) => break res,
             Err(err) => err,
        };
        // retry logic...
#       _ = err;
    }
}
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L286).
