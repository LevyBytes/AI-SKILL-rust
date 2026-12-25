# Syntax index: keywords

## Syntax index

This appendix provides an index of tokens and common forms with links to where those elements are defined.

## Keywords

| Keyword       | Use |
|---------------|-----|
| `_`           | [wildcard pattern](../../patterns/wildcard-pattern.md), [inferred const](../../items/generic-parameters/const-arguments-braces-and-inference.md), [inferred type](../../type-system/types/inferred-type.md), [placeholder lifetime](../../type-system/lifetime-elision/lifetime-elision-in-functions.md), [constant items](../../items/constant-items/constant-items.md), [extern crate](../../items/extern-crate-and-no-link.md), [use declarations](../../items/use-declarations/use-declarations.md), [destructuring assignment](../../statements-and-expressions/expressions/underscore-expressions.md) |
| `abstract`    | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `as`          | [extern crate](../../items/extern-crate-and-no-link.md), [use declarations](../../items/use-declarations/use-declarations.md), [type cast expressions](../../statements-and-expressions/expressions/operator-expressions/casts/type-cast-expressions.md), [qualified paths](../../names/paths/qualified-paths.md) |
| `async`       | [async functions](../../items/functions/async-functions.md), [async blocks](../../statements-and-expressions/expressions/block-expressions/async-blocks.md), [async closures](../../statements-and-expressions/expressions/async-closures.md) |
| `await`       | [await expressions](../../statements-and-expressions/expressions/await-expressions.md) |
| `become`      | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `box`         | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `break`       | [break expressions](../../statements-and-expressions/expressions/loop-expressions/break-expressions.md) |
| `const`       | [const functions](../../constant-evaluation/const-functions.md), [const items](../../items/constant-items/constant-items.md), [const generics](../../items/generic-parameters/const-generic-parameters-and-allowed-types.md), [const blocks](../../statements-and-expressions/expressions/block-expressions/const-blocks.md), [raw borrow operator](../../statements-and-expressions/expressions/operator-expressions/raw-borrow-operators.md), [raw pointer type](../../type-system/types/pointer-types.md), [const assembly operands](../../inline-assembly/the-inout-inlateout-sym-and-const-operands.md) |
| `continue`    | [continue expressions](../../statements-and-expressions/expressions/loop-expressions/continue-expressions.md) |
| `crate`       | [extern crate](../../items/extern-crate-and-no-link.md), [visibility](../../names/visibility-and-privacy.md), [paths](../../names/paths/simple-paths.md) |
| `do`          | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `dyn`         | [trait objects](../../type-system/types/trait-objects.md) |
| `else`        | [let statements](../../statements-and-expressions/statements/item-and-let-declaration-statements.md), [if expressions](../../statements-and-expressions/expressions/if-expressions/if-conditions-and-branches.md) |
| `enum`        | [enumerations](../../items/enumerations/enum-syntax-and-constructors.md) |
| `extern`      | [extern crate](../../items/extern-crate-and-no-link.md), [extern function qualifier](../../items/functions/extern-function-qualifier.md), [external blocks](../../items/external-blocks/external-blocks.md), [extern function pointer types](../../type-system/types/function-pointer-types.md) |
| `false`       | [boolean type](../../type-system/types/boolean-type.md), [boolean expressions](../../statements-and-expressions/expressions/literal-expressions/literal-and-boolean-literal-expressions.md), [configuration predicates](../../conditional-compilation/configuration-predicates.md) |
| `final`       | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `fn`          | [functions](../../items/functions/functions.md), [function pointer types](../../type-system/types/function-pointer-types.md) |
| `for`         | [trait implementations](../../items/implementations/trait-implementations-and-the-orphan-rule.md), [iterator loops](../../statements-and-expressions/expressions/loop-expressions/iterator-loops.md), [higher-ranked trait bounds](../../type-system/trait-and-lifetime-bounds/higher-ranked-trait-bounds.md) |
| `gen`         | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `if`          | [if expressions](../../statements-and-expressions/expressions/if-expressions/if-conditions-and-branches.md), [match guards](../../statements-and-expressions/expressions/match-expressions/match-guards.md) |
| `impl`        | [inherent impls](../../items/implementations/inherent-implementations.md), [trait impls](../../items/implementations/trait-implementations-and-the-orphan-rule.md), [impl trait types](../../type-system/types/impl-trait-type/abstract-return-types.md), [anonymous type parameters](../../type-system/types/impl-trait-type/anonymous-type-parameters.md) |
| `in`          | [visibility](../../names/visibility-and-privacy.md), [iterator loops](../../statements-and-expressions/expressions/loop-expressions/iterator-loops.md), [assembly operands](../../inline-assembly/the-in-out-and-lateout-operands.md) |
| `let`         | [let statements](../../statements-and-expressions/statements/item-and-let-declaration-statements.md), [`if let` patterns](../../statements-and-expressions/expressions/if-expressions/if-let-patterns.md) |
| `loop`        | [infinite loops](../../statements-and-expressions/expressions/loop-expressions/loops-and-infinite-loops.md) |
| `macro_rules` | [macros by example](../../macros/macros-and-macro-rules-syntax.md) |
| `macro`       | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `match`       | [match expressions](../../statements-and-expressions/expressions/match-expressions/scrutinee-and-arms.md) |
| `mod`         | [modules](../../items/modules.md) |
| `move`        | [closure expressions](../../statements-and-expressions/expressions/closure-expressions.md), [async blocks](../../statements-and-expressions/expressions/block-expressions/async-blocks.md) |
| `mut`         | [borrow expressions](../../statements-and-expressions/expressions/operator-expressions/borrow-operators.md), [identifier patterns](../../patterns/identifier-pattern-bindings-and-subpatterns.md), [reference patterns](../../patterns/reference-patterns.md), [struct patterns](../../patterns/struct-pattern-fields-and-shorthand.md), [reference types](../../type-system/types/pointer-types.md), [raw pointer types](../../type-system/types/pointer-types.md), [self parameters](../../items/functions/function-parameters-and-body.md), [static items](../../items/static-items/static-items.md) |
| `override`    | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `priv`        | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `pub`         | [visibility](../../names/visibility-and-privacy.md) |
| `raw`         | [borrow expressions](../../statements-and-expressions/expressions/operator-expressions/borrow-operators.md), [raw assembly](../../inline-assembly/the-nostack-att-syntax-and-raw-options.md) |
| `ref`         | [identifier patterns](../../patterns/identifier-pattern-bindings-and-subpatterns.md), [struct patterns](../../patterns/struct-pattern-fields-and-shorthand.md) |
| `return`      | [return expressions](../../statements-and-expressions/expressions/return-expressions.md) |
| `safe`        | [external block functions](../../items/external-blocks/foreign-functions-and-statics.md), [external block statics](../../items/external-blocks/foreign-functions-and-statics.md) |
| `self`        | [extern crate](../../items/extern-crate-and-no-link.md), [self parameters](../../items/functions/function-parameters-and-body.md), [visibility](../../names/visibility-and-privacy.md), [`self` paths](../../names/paths/self-module.md) |
| `Self`        | [`Self` type paths](../../names/paths/self-type.md), [use bounds](../../type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md) |
| `static`      | [static items](../../items/static-items/static-items.md), [`'static` lifetimes](../../type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md) |
| `struct`      | [structs](../../items/structs.md) |
| `super`       | [super paths](../../names/paths/super-module.md), [visibility](../../names/visibility-and-privacy.md) |
| `trait`       | [trait items](../../items/traits/traits.md) |
| `true`        | [boolean type](../../type-system/types/boolean-type.md), [boolean expressions](../../statements-and-expressions/expressions/literal-expressions/literal-and-boolean-literal-expressions.md), [configuration predicates](../../conditional-compilation/configuration-predicates.md) |
| `try`         | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `type`        | [type aliases](../../items/type-aliases.md) |
| `typeof`      | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `union`       | [union items](../../items/unions/unions.md) |
| `unsafe`      | [unsafe blocks](../../statements-and-expressions/expressions/block-expressions/unsafe-blocks.md), [unsafe attributes](../../attributes/attributes.md), [unsafe modules](../../items/modules.md), [unsafe functions](../../unsafety/the-unsafe-keyword.md), [unsafe external blocks](../../unsafety/the-unsafe-keyword.md), [unsafe external functions](../../items/external-blocks/foreign-functions-and-statics.md), [unsafe external statics](../../items/external-blocks/foreign-functions-and-statics.md), [unsafe traits](../../items/traits/traits.md), [unsafe trait implementations](../../items/implementations/trait-implementations-and-the-orphan-rule.md) |
| `unsized`     | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `use`         | [use items](../../items/use-declarations/use-declarations.md), [use bounds](../../type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md) |
| `virtual`     | [reserved keyword](../../lexical-structure/reserved-keywords.md) |
| `where`       | [where clauses](../../items/generic-parameters/where-clauses.md) |
| `while`       | [predicate loops](../../statements-and-expressions/expressions/loop-expressions/predicate-loops-and-condition-chains.md) |
| `yield`       | [reserved keyword](../../lexical-structure/reserved-keywords.md) |

Source: [`syntax-index`](https://doc.rust-lang.org/1.100.1/reference/syntax-index.html).
