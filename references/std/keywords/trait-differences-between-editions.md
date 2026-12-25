# Keyword `trait`: parameter patterns in the 2015 and 2018 editions

## Differences between the 2015 and 2018 editions

In the 2015 edition the parameters pattern was not needed for traits:

```rust,edition2015
# #![allow(anonymous_parameters)]
trait Tr {
    fn f(i32);
}
```

This behavior is no longer valid in edition 2018.

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1765).
