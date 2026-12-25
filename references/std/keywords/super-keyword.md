# Keyword `super`

The parent of the current [module](../../language/items/modules.md).

```rust
# #![allow(dead_code)]
# fn main() {}
mod a {
    pub fn foo() {}
}
mod b {
    pub fn foo() {
        super::a::foo(); // call a's foo function
    }
}
```

It is also possible to use `super` multiple times: `super::super::foo`,
going up the ancestor chain.

See the [Reference](../../language/names/paths/super-module.md) for more information.

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1739).
