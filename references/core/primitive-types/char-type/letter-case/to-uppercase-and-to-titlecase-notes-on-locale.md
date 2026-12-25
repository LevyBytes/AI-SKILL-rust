# `char`: `to_uppercase` and `to_titlecase` ignore the locale

## `to_titlecase`: Note on locale

As stated above, this method is locale-insensitive.
If you need locale support, consider using an external crate,
like [`icu_casemap`](https://crates.io/crates/icu_casemap)
which is developed by Unicode. A description of one common
locale-dependent casing issue follows (there are others):

In Turkish and Azeri, the equivalent of 'i' in Latin has five forms instead of two:

* 'Dotless': I / ı, sometimes written ï
* 'Dotted': İ / i

Note that the lowercase dotted 'i' is the same codepoint as the Latin. Therefore:

```rust
#![feature(titlecase)]
let upper_i = 'i'.to_titlecase().to_string();
```

`'i'`'s correct titlecase relies on the language of the text: if we're
in `en-US`, it should be `"I"`, but if we're in `tr-TR` or `az-AZ`, it should
be `"İ"`. `to_titlecase()` does not take this into account, and so:

```rust
#![feature(titlecase)]
let upper_i = 'i'.to_titlecase().to_string();

assert_eq!(upper_i, "I");
```

holds across languages.

## `to_uppercase`: Note on locale

As stated above, this method is locale-insensitive.
If you need locale support, consider using an external crate,
like [`icu_casemap`](https://crates.io/crates/icu_casemap)
which is developed by Unicode. A description of one common
locale-dependent casing issue follows (there are others):

In Turkish and Azeri, the equivalent of 'i' in Latin has five forms instead of two:

* 'Dotless': I / ı, sometimes written ï
* 'Dotted': İ / i

Note that the lowercase dotted 'i' is the same codepoint as the Latin. Therefore:

```rust
let upper_i = 'i'.to_uppercase().to_string();
```

`'i'`'s correct uppercase relies on the language of the text: if we're
in `en-US`, it should be `"I"`, but if we're in `tr-TR` or `az-AZ`, it should
be `"İ"`. `to_uppercase()` does not take this into account, and so:

```rust
let upper_i = 'i'.to_uppercase().to_string();

assert_eq!(upper_i, "I");
```

holds across languages.

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1604).
