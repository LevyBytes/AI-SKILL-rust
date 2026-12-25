# Syntax index: expressions

| Expression                | Use |
|---------------------------|-----|
| `\|…\| expr` `\|…\| -> Type { … }` | [closures](../../statements-and-expressions/expressions/closure-expressions.md) |
| `ident::…`                | [paths](../../names/paths/simple-paths.md) |
| `::crate_name::…`         | [explicit crate paths](../../names/paths/global-paths.md) |
| `crate::…`                | [crate-relative paths](../../names/paths/crate-and-dollar-crate.md) |
| `self::…`                 | [module-relative paths](../../names/paths/self-module.md) |
| `super::…`                | [parent module paths](../../names/paths/super-module.md) |
| `Type::…` `<Type as Trait>::ident` | [associated items](../../items/associated-items/associated-items.md) |
| `<Type>::…`               | [qualified paths](../../names/paths/qualified-paths.md) which can be used for types without names such as `<&T>::…`, `<[T]>::…`, etc. |
| `Trait::method(…)` `Type::method(…)` `<Type as Trait>::method(…)` | [disambiguated method calls](../../statements-and-expressions/expressions/disambiguating-function-calls.md) |
| `method::<…>(…)` `path::<…>` | [generic arguments](../../items/generic-parameters/generic-parameters.md), aka turbofish |
| `()`                      | [unit](../../type-system/types/tuple-types.md) |
| `(expr)`                  | [parenthesized expressions](../../statements-and-expressions/expressions/grouped-expressions.md) |
| `(expr,)`                 | [single-element tuple expressions](../../statements-and-expressions/expressions/tuple-and-tuple-indexing-expressions.md) |
| `(expr, …)`               | [tuple expressions](../../statements-and-expressions/expressions/tuple-and-tuple-indexing-expressions.md) |
| `expr(expr, …)`           | [call expressions](../../statements-and-expressions/expressions/call-expressions.md) |
| `expr.0`, `expr.1`, …     | [tuple indexing expressions](../../statements-and-expressions/expressions/tuple-and-tuple-indexing-expressions.md) |
| `expr.ident`              | [field access expressions](../../statements-and-expressions/expressions/field-access-expressions.md) |
| `{…}`                     | [block expressions](../../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md) |
| `Type {…}`                | [struct expressions](../../statements-and-expressions/expressions/struct-expressions.md) |
| `Type(…)`                 | [tuple struct constructors](../../items/structs.md) |
| `[…]`                     | [array expressions](../../statements-and-expressions/expressions/array-expressions.md) |
| `[expr; len]`             | [repeat array expressions](../../statements-and-expressions/expressions/array-expressions.md) |
| `expr[..]`, `expr[a..]`, `expr[..b]`, `expr[a..b]`, `expr[a..=b]`, `expr[..=b]` | [array and slice indexing expressions](../../statements-and-expressions/expressions/array-and-slice-indexing-expressions.md) |
| `if expr {…} else {…}`    | [if expressions](../../statements-and-expressions/expressions/if-expressions/if-conditions-and-branches.md) |
| `match expr { pattern => {…} }` | [match expressions](../../statements-and-expressions/expressions/match-expressions/scrutinee-and-arms.md) |
| `loop {…}`                | [infinite loop expressions](../../statements-and-expressions/expressions/loop-expressions/loops-and-infinite-loops.md) |
| `while expr {…}`          | [predicate loop expressions](../../statements-and-expressions/expressions/loop-expressions/predicate-loops-and-condition-chains.md) |
| `for pattern in expr {…}` | [iterator loops](../../statements-and-expressions/expressions/loop-expressions/iterator-loops.md) |
| `&expr` `&mut expr`    | [borrow expressions](../../statements-and-expressions/expressions/operator-expressions/borrow-operators.md) |
| `&raw const expr` `&raw mut expr` | [raw borrow expressions](../../statements-and-expressions/expressions/operator-expressions/raw-borrow-operators.md) |
| `*expr`                   | [dereference expressions](../../statements-and-expressions/expressions/operator-expressions/the-dereference-operator.md) |
| `expr?`                   | [try propagation expressions](../../statements-and-expressions/expressions/operator-expressions/try-operator-on-option-result-and-control-flow.md) |
| `-expr`                   | [negation expressions](../../statements-and-expressions/expressions/operator-expressions/negation-operators.md) |
| `!expr`                   | [bitwise and logical NOT expressions](../../statements-and-expressions/expressions/operator-expressions/negation-operators.md) |
| `expr as Type`            | [type cast expressions](../../statements-and-expressions/expressions/operator-expressions/casts/type-cast-expressions.md) |

Source: [`syntax-index`](https://doc.rust-lang.org/1.100.1/reference/syntax-index.html#expressions).
