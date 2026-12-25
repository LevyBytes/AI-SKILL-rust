# Syntax index: patterns

[Patterns](../../patterns/patterns.md) are used to match values.

| Pattern                           | Use |
|-----------------------------------|-----|
| `"foo"`, `'a'`, `123`, `2.4`, …   | [literal patterns](../../patterns/literal-patterns.md) |
| `ident`                           | [identifier patterns](../../patterns/identifier-pattern-bindings-and-subpatterns.md) |
| `_`                               | [wildcard pattern](../../patterns/wildcard-pattern.md) |
| `..`                              | [rest pattern](../../patterns/rest-pattern.md) |
| `a..`, `..b`, `a..b`, `a..=b`, `..=b` | [range patterns](../../patterns/range-pattern-forms-and-bounds.md) |
| `&pattern` `&mut pattern`      | [reference patterns](../../patterns/reference-patterns.md) |
| `path {…}`                        | [struct patterns](../../patterns/struct-pattern-fields-and-shorthand.md) |
| `path(…)`                         | [tuple struct patterns](../../patterns/tuple-struct-patterns.md) |
| `(pattern, …)`                    | [tuple patterns](../../patterns/tuple-patterns.md) |
| `(pattern)`                       | [grouped patterns](../../patterns/grouped-patterns.md) |
| `[pattern, …]`                    | [slice patterns](../../patterns/slice-patterns.md) |
| `CONST`, `Enum::Variant`, …       | [path patterns](../../patterns/path-patterns.md) |

Source: [`syntax-index`](https://doc.rust-lang.org/1.100.1/reference/syntax-index.html#patterns).
