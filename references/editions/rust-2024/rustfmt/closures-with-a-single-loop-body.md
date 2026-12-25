# Force block closures for closures with a single loop body

Closures with a single loop are now formatted as a block expression.

**Style edition 2021:**

```rust,ignore
fn main() {
    thread::spawn(|| loop {
        println!("iteration");
    });
}
```

**Style edition 2024:**

```rust,ignore
fn main() {
    thread::spawn(|| {
        loop {
            println!("iteration");
        }
    });
}
```

Source: [`rustfmt-formatting-fixes`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/rustfmt-formatting-fixes.html#force-block-closures-for-closures-with-a-single-loop-body).
