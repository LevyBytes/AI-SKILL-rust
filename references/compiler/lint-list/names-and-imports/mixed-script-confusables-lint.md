# `mixed_script_confusables` lint (warn by default)

The `mixed_script_confusables` lint detects visually confusable
characters in identifiers between different [scripts](<https:/en.wikipedia.org/wiki/Script_(Unicode)>).

## Example

```rust
// The Japanese katakana character エ can be confused with the Han character 工.
const エ: &'static str = "アイウ";
```

This will produce:

```text
warning: the usage of Script Group `Japanese, Katakana` in this crate consists solely of mixed script confusables
 --> lint_example.rs:3:7
  |
3 | const エ: &'static str = "アイウ";
  |       ^^
  |
  = note: the usage includes 'エ' (U+30A8)
  = note: please recheck to make sure their usages are indeed what you want
  = note: `#[warn(mixed_script_confusables)]` on by default
```

## Explanation

This lint warns when characters between different scripts may appear
visually similar, which can cause confusion.

If the crate contains other identifiers in the same script that have
non-confusable characters, then this lint will *not* be issued. For
example, if the example given above has another identifier with
katakana characters (such as `let カタカナ = 123;`), then this indicates
that you are intentionally using katakana, and it will not warn about
it.

Note that the set of confusable characters may change over time.
Beware that if you "forbid" this lint that existing code may fail in
the future.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#mixed-script-confusables).
