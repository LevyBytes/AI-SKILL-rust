# *small* items

In many places in this guide we specify formatting that depends on a code
construct being *small*. For example, single-line vs multi-line struct
literals:

```rust
// Normal formatting
Foo {
    f1: an_expression,
    f2: another_expression(),
}

// "small" formatting
Foo { f1, f2 }
```

We leave it to individual tools to decide on exactly what *small* means. In
particular, tools are free to use different definitions in different
circumstances.

Some suitable heuristics are the size of the item (in characters) or the
complexity of an item (for example, that all components must be simple names,
not more complex sub-expressions). For more discussion on suitable heuristics,
see [this issue](https://github.com/rust-lang-nursery/fmt-rfcs/issues/47).

- [Non-formatting conventions](../names-and-other-advice.md)
- [Cargo.toml conventions](../cargo-toml-conventions.md)
- [Principles used for deciding these guidelines](../guiding-principles-and-rationale.md)

Source: [`README`](https://doc.rust-lang.org/1.100.1/style-guide/index.html#small-items).
