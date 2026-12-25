# Rustfmt: format the last expression-statement as an expression

The last statement in a block which is an expression is now formatted as an expression.

**Style edition 2021:**

```rust,ignore
fn main() {
    let toto = || {
        if true {
            42
        } else {
            24
        }
    };

    {
        T
    }
}
```

**Style edition 2024:**

```rust,ignore
fn main() {
    let toto = || {
        if true { 42 } else { 24 }
    };

    { T }
}
```

Source: [`rustfmt-formatting-fixes`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/rustfmt-formatting-fixes.html#format-the-last-expression-statement-as-an-expression).
