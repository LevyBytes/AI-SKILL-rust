# Pattern binding scopes

r[names.scopes.pattern-bindings]

r[names.scopes.pattern-bindings.intro]
The scope of a local variable [pattern](../../patterns/patterns.md) binding depends on where it is used:

r[names.scopes.pattern-bindings.let]

* [`let` statement](../../statements-and-expressions/statements/item-and-let-declaration-statements.md#let-statements) bindings range from just after the `let` statement until the end of the block where it is declared.
r[names.scopes.pattern-bindings.parameter]
* [Function parameter](../../items/functions/function-parameters-and-body.md#function-parameters) bindings are within the body of the function.
r[names.scopes.pattern-bindings.closure]
* [Closure parameter](../../statements-and-expressions/expressions/closure-expressions.md) bindings are within the closure body.
r[names.scopes.pattern-bindings.loop]
* [`for`](../../statements-and-expressions/expressions/loop-expressions/iterator-loops.md) bindings are within the loop body.
r[names.scopes.pattern-bindings.let-chains]
* [`if let`](../../statements-and-expressions/expressions/if-expressions/if-let-patterns.md#if-let-patterns) and [`while let`](../../statements-and-expressions/expressions/loop-expressions/while-let-patterns.md#while-let-patterns) bindings are valid in the following conditions as well as the consequent block.
r[names.scopes.pattern-bindings.match-arm]
* [`match` arms](../../statements-and-expressions/expressions/match-expressions/scrutinee-and-arms.md) bindings are within the [match guard](../../statements-and-expressions/expressions/match-expressions/match-guards.md#match-guards) and the match arm expression.
r[names.scopes.pattern-bindings.match-guard-let]
* [`match` guard `let`](../../statements-and-expressions/expressions/match-expressions/match-guards.md) bindings are valid in the following guard conditions and the match arm expression.

r[names.scopes.pattern-bindings.items]
Local variable scopes do not extend into item declarations.

## Pattern binding shadowing

r[names.scopes.pattern-bindings.shadow]
Pattern bindings are allowed to shadow any name in scope with the following exceptions which are an error:

* [Const generic parameters](../../items/generic-parameters/const-generic-parameters-and-allowed-types.md)
* [Static items](../../items/static-items/static-items.md)
* [Const items](../../items/constant-items/constant-items.md)
* Constructors for [structs](../../items/structs.md) and [enums](../../items/enumerations/enum-syntax-and-constructors.md)

The following example illustrates how local bindings can shadow item declarations:

```rust
fn shadow_example() {
    // Since there are no local variables in scope yet, this resolves to the function.
    foo(); // prints `function`
    let foo = || println!("closure");
    fn foo() { println!("function"); }
    // This resolves to the local closure since it shadows the item.
    foo(); // prints `closure`
}
```

Source: [`scopes`](https://doc.rust-lang.org/1.100.1/reference/names/scopes.html#pattern-binding-scopes).
