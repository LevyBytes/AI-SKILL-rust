# Weak keywords

r[lex.keywords.weak]

r[lex.keywords.weak.intro]
Weak keywords have special meaning only in certain contexts. For example, it is possible to declare a variable or method with the name `union`.

r[lex.keywords.weak.syntax]

```grammar,lexer
@root WEAK_KEYWORDS ->
      `'static`
    | `macro_rules`
    | `raw`
    | `safe`
    | `union`
```

r[lex.keywords.weak.macro_rules]

* `macro_rules` is used to create custom [macros](../macros/macros-and-macro-rules-syntax.md).

r[lex.keywords.weak.union]

* `union` is used to declare a [union](../items/unions/unions.md) and is only a keyword when used in a union declaration.

r[lex.keywords.weak.lifetime-static]

* `'static` is used for the static lifetime and cannot be used as a [generic lifetime parameter](../items/generic-parameters/generic-parameters.md) or [loop label](../statements-and-expressions/expressions/loop-expressions/loop-labels.md#loop-labels)

  ```compile_fail
  // error[E0262]: invalid lifetime parameter name: `'static`
  fn invalid_lifetime_parameter<'static>(s: &'static str) -> &'static str { s }
  ```

r[lex.keywords.weak.safe]

* `safe` is used for functions and statics, which has meaning in [external blocks](../items/external-blocks/external-blocks.md).

r[lex.keywords.weak.raw]

* `raw` is used for [raw borrow operators](../statements-and-expressions/expressions/operator-expressions/raw-borrow-operators.md), and is only a keyword when matching a raw borrow operator form (such as `&raw const expr` or `&raw mut expr`).

r[lex.keywords.weak.dyn.edition2018]

> [!EDITION-2018]
> In the 2015 edition, [`dyn`](../type-system/types/trait-objects.md) is a keyword when used in a type position followed by a path that does not start with `::` or `<`, a lifetime, a question mark, a `for` keyword or an opening parenthesis.
>
> Beginning in the 2018 edition, `dyn` has been promoted to a strict keyword.

Source: [`keywords`](https://doc.rust-lang.org/1.100.1/reference/keywords.html#weak-keywords).
