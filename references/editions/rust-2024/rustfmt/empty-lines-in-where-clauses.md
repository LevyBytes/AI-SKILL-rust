# Empty lines in where clauses are now removed

Empty lines in a `where` clause are now removed.

**Style edition 2021:**

```rust,ignore
fn foo<T>(_: T)
where
    T: std::fmt::Debug,

    T: std::fmt::Display,
{
}
```

**Style edition 2024:**

```rust,ignore
fn foo<T>(_: T)
where
    T: std::fmt::Debug,
    T: std::fmt::Display,
{
}
```

Source: [`rustfmt-formatting-fixes`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/rustfmt-formatting-fixes.html#empty-lines-in-where-clauses-are-now-removed).
