# Avoid extra space in nested tuple indexing expression

Nested tuple indexing expressions would incorrectly include an extra space.

**Style edition 2021:**

```rust,ignore
fn main() {
    let _ = ((1,),).0 .0;
}
```

**Style edition 2024:**

```rust,ignore
fn main() {
    let _ = ((1,),).0.0;
}
```

Source: [`rustfmt-formatting-fixes`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/rustfmt-formatting-fixes.html#avoid-extra-space-in-nested-tuple-indexing-expression).
