# `char`: `to_lowercase` and Greek sigma, Turkish and Azeri

## Notes on context and locale

As stated earlier, this method does not take into account language or context.
Below is a non-exhaustive list of situations where this can be relevant.
If you need to handle locale-depedendent casing in your code, consider using
an external crate, like [`icu_casemap`](https://crates.io/crates/icu_casemap)
which is developed by Unicode.

### Greek sigma

In Greek, the letter simga (uppercase 'Σ') has two lowercase forms:
'σ' which is used in most situations, and 'ς' which appears only
at the end of a word. [`char::to_lowercase()`](to-lowercase.md) always uses the first form:

```rust
assert_eq!('Σ'.to_lowercase().to_string(), "σ");
```

`str::to_lowercase()` (only available with the `alloc` crate)
*does* properly handle this contextual mapping,
so prefer using that method if you can. Alternatively, you can use
[`is_cased()`](is-cased-is-titlecase-and-case.md#is_cased) and [`is_case_ignorable()`](is-case-ignorable.md) to implement it yourself.
See `Final_Sigma` in [Table 3.17](https://www.unicode.org/versions/latest/core-spec/chapter-3/#G54277) of the Unicode Standard,
along with [`SpecialCasing.txt`](https://www.unicode.org/Public/UCD/latest/ucd/SpecialCasing.txt), for more details.

### Turkish and Azeri I/ı/İ/i

In Turkish and Azeri, the equivalent of 'i' in Latin has five forms instead of two:

* 'Dotless': I / ı, sometimes written ï
* 'Dotted': İ / i

Note that the uppercase undotted 'I' is the same codepoint as the Latin. Therefore:

```rust
let lower_i = 'I'.to_lowercase().to_string();
```

`'I'`'s correct lowercase relies on the language of the text: if we're
in `en-US`, it should be `"i"`, but if we're in `tr-TR` or `az-AZ`, it should
be `"ı"`. `to_lowercase()` does not take this into account, and so:

```rust
let lower_i = 'I'.to_lowercase().to_string();

assert_eq!(lower_i, "i");
```

holds across languages.

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1425).
