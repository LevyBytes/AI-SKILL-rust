# Keywords `true` and `false`

## `false`

A value of type [`bool`](../../core/primitive-types/bool-type/bool-type.md) representing logical **false**.

`false` is the logical opposite of `true`.

See the documentation for `true` for more information.

## `true`

A value of type [`bool`](../../core/primitive-types/bool-type/bool-type.md) representing logical **true**.

Logically `true` is not equal to `false`.

### Control structures that check for **true**

Several of Rust's control structures will check for a `bool` condition evaluating to **true**.

  * The condition in an [`if`](if-keyword.md) expression must be of type `bool`.
    Whenever that condition evaluates to **true**, the `if` expression takes
    on the value of the first block. If however, the condition evaluates
    to `false`, the expression takes on value of the `else` block if there is one.

  * [`while`](while-keyword.md) is another control flow construct expecting a `bool`-typed condition.
    As long as the condition evaluates to **true**, the `while` loop will continually
    evaluate its associated block.

  * [`match`](../../language/statements-and-expressions/expressions/match-expressions/match-guards.md#match-guards) arms can have guard clauses on them.

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L485).
