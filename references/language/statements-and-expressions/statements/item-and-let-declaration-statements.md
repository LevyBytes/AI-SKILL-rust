# Declaration statements: item declarations and `let` statements

r[statement.decl]

A *declaration statement* is one that introduces one or more *names* into the enclosing statement block. The declared names may denote new variables or new [items](../../items/items.md).

The two kinds of declaration statements are item declarations and `let` statements.

## Item declarations

r[statement.item]

r[statement.item.intro]
An *item declaration statement* has a syntactic form identical to an [item declaration](../../items/items.md) within a [module](../../items/modules.md).

r[statement.item.scope]
Declaring an item within a statement block restricts its [scope](../../names/scopes/item-scopes.md) to the block containing the statement. The item is not given a [canonical path](../../names/paths/canonical-paths.md#canonical-paths) nor are any sub-items it may declare.

r[statement.item.associated-scope]
The exception to this is that associated items defined by [implementations](../../items/implementations/implementations.md) are still accessible in outer scopes as long as the item and, if applicable, trait are accessible. It is otherwise identical in meaning to declaring the item inside a module.

r[statement.item.outer-generics]
There is no implicit capture of the containing function's generic parameters, parameters, and local variables. For example, `inner` may not access `outer_var`.

```rust
fn outer() {
  let outer_var = true;

  fn inner() { /* outer_var is not in scope here */ }

  inner();
}
```

## `let` statements

r[statement.let]

r[statement.let.syntax]

```grammar,statements
LetStatement ->
    OuterAttribute* `let` PatternNoTopAlt ( `:` Type )?
    (
          `=` Expression
        | `=` Expression _except [LazyBooleanExpression] or end with a `}`_
              `else` BlockExpressionNoInnerAttributes
    )? `;`
```

r[statement.let.intro]
A *`let` statement* introduces a new set of [variables](../../memory-allocation-and-variables.md), given by a [pattern](../../patterns/patterns.md). The pattern is followed optionally by a type annotation and then either ends, or is followed by an initializer expression plus an optional `else` block.

r[statement.let.inference]
When no type annotation is given, the compiler will infer the type, or signal an error if insufficient type information is available for definite inference.

r[statement.let.scope]
Any variables introduced by a variable declaration are visible from the point of declaration until the end of the enclosing block scope, except when they are shadowed by another variable declaration.

r[statement.let.constraint]
If an `else` block is not present, the pattern must be irrefutable. If an `else` block is present, the pattern may be refutable.

r[statement.let.behavior]
If the pattern does not match (this requires it to be refutable), the `else` block is executed. The `else` block must always diverge (evaluate to the [never type](../../type-system/types/never-type.md)).

```rust
let (mut v, w) = (vec![1, 2, 3], 42); // The bindings may be mut or const
let Some(t) = v.pop() else { // Refutable patterns require an else block
    panic!(); // The else block must diverge
};
let [u, v] = [v[0], v[1]] else { // This pattern is irrefutable, so the compiler
                                 // will lint as the else block is redundant.
    panic!();
};
```

Source: [`statements`](https://doc.rust-lang.org/1.100.1/reference/statements.html#declaration-statements).
