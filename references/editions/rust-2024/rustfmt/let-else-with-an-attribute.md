# Fixed formatting of a let-else statement with an attribute

If a let-else statement had an attribute, then it would cause the `else` clause to incorrectly wrap the `else` part separately.

**Style edition 2021:**

```rust,ignore
fn main() {
    #[cfg(target_os = "linux")]
    let x = 42
    else {
        todo!()
    };

    // This is the same without an attribute.
    let x = 42 else { todo!() };
}
```

**Style edition 2024:**

```rust,ignore
fn main() {
    #[cfg(target_os = "linux")]
    let x = 42 else { todo!() };

    // This is the same without an attribute.
    let x = 42 else { todo!() };
}
```

Source: [`rustfmt-formatting-fixes`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/rustfmt-formatting-fixes.html#fixed-formatting-of-a-let-else-statement-with-an-attribute).
