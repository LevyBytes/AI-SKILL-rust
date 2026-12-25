# `confusable_idents` lint (warn by default)

The `confusable_idents` lint detects visually confusable pairs between
identifiers.

## Example

```rust
// Latin Capital Letter E With Caron
pub const Ě: i32 = 1;
// Latin Capital Letter E With Breve
pub const Ĕ: i32 = 2;
```

This will produce:

```text
warning: found both `Ě` and `Ĕ` as identifiers, which look alike
 --> lint_example.rs:5:11
  |
3 | pub const Ě: i32 = 1;
  |           - other identifier used here
4 | // Latin Capital Letter E With Breve
5 | pub const Ĕ: i32 = 2;
  |           ^ this identifier can be confused with `Ě`
  |
  = note: `#[warn(confusable_idents)]` on by default
```

## Explanation

This lint warns when different identifiers may appear visually similar,
which can cause confusion.

The confusable detection algorithm is based on [Unicode® Technical
Standard #39 Unicode Security Mechanisms Section 4 Confusable
Detection](https://www.unicode.org/reports/tr39/#Confusable_Detection). For every distinct identifier X execute
the function `skeleton(X)`. If there exist two distinct identifiers X
and Y in the same crate where `skeleton(X) = skeleton(Y)` report it.
The compiler uses the same mechanism to check if an identifier is too
similar to a keyword.

Note that the set of confusable characters may change over time.
Beware that if you "forbid" this lint that existing code may fail in
the future.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#confusable-idents).
