# `char`: `to_casefold_unnormalized` ignores the locale

## Note on locale

In Turkish and Azeri, the equivalent of 'i' in Latin has five forms instead of two:

* 'Dotless': I / ı, sometimes written ï
* 'Dotted': İ / i

Note that the uppercase undotted 'I' is the same codepoint as the Latin. Therefore:

```rust
#![feature(casefold)]
let casefold_i = 'I'.to_casefold_unnormalized().to_string();
```

`'I'`'s correct case folding relies on the language of the text: if we're
in `en-US`, it should be `"i"`, but if we're in `tr-TR` or `az-AZ`, it should
be `"ı"`. `to_casefold_unnormalized()` does not take this into account, and so:

```rust
#![feature(casefold)]
let casefold_i = 'I'.to_casefold_unnormalized().to_string();

assert_eq!(casefold_i, "i");
```

holds across languages.

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1818).
