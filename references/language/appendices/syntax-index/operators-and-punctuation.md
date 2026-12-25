# Syntax index: operators and punctuation

| Symbol | Name        | Use |
|--------|-------------|-----|
| `+`    | Plus        | [addition](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md), [trait bounds](../../type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md), [macro Kleene matcher](../../macros/repetitions.md) |
| `-`    | Minus       | [subtraction](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md), [negation](../../statements-and-expressions/expressions/operator-expressions/negation-operators.md) |
| `*`    | Star        | [multiplication](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md), [dereference](../../statements-and-expressions/expressions/operator-expressions/the-dereference-operator.md), [raw pointers](../../type-system/types/pointer-types.md), [macro Kleene matcher](../../macros/repetitions.md), [glob imports](../../items/use-declarations/glob-imports.md) |
| `/`    | Slash       | [division](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md) |
| `%`    | Percent     | [remainder](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md) |
| `^`    | Caret       | [bitwise and logical XOR](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md) |
| `!`    | Not         | [bitwise and logical NOT](../../statements-and-expressions/expressions/operator-expressions/negation-operators.md), [macro calls](../../macros/where-macros-can-be-invoked.md), [inner attributes](../../attributes/attributes.md), [never type](../../type-system/types/never-type.md), [negative impls](../../items/implementations/implementations.md) |
| `&`    | And         | [bitwise and logical AND](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md), [borrow](../../statements-and-expressions/expressions/operator-expressions/borrow-operators.md), [references](../../type-system/types/pointer-types.md), [reference patterns](../../patterns/reference-patterns.md) |
| `\|`   | Or | [bitwise and logical OR](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md), [closures](../../statements-and-expressions/expressions/closure-expressions.md), [or patterns](../../patterns/or-patterns.md), [if let](../../statements-and-expressions/expressions/if-expressions/if-let-patterns.md), [while let](../../statements-and-expressions/expressions/loop-expressions/while-let-patterns.md) |
| `&&`   | AndAnd      | [lazy AND](../../statements-and-expressions/expressions/operator-expressions/lazy-boolean-operators.md), [borrow](../../statements-and-expressions/expressions/operator-expressions/borrow-operators.md), [references](../../type-system/types/pointer-types.md), [reference patterns](../../patterns/reference-patterns.md) |
| `\|\|` | OrOr | [lazy OR](../../statements-and-expressions/expressions/operator-expressions/lazy-boolean-operators.md), [closures](../../statements-and-expressions/expressions/closure-expressions.md) |
| `<<`   | Shl         | [shift left](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md), [nested generics](../../items/generic-parameters/generic-parameters.md) |
| `>>`   | Shr         | [shift right](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md), [nested generics](../../items/generic-parameters/generic-parameters.md) |
| `+=`   | PlusEq      | [addition assignment](../../statements-and-expressions/expressions/operator-expressions/compound-assignment-and-its-operand-types.md) |
| `-=`   | MinusEq     | [subtraction assignment](../../statements-and-expressions/expressions/operator-expressions/compound-assignment-and-its-operand-types.md) |
| `*=`   | StarEq      | [multiplication assignment](../../statements-and-expressions/expressions/operator-expressions/compound-assignment-and-its-operand-types.md) |
| `/=`   | SlashEq     | [division assignment](../../statements-and-expressions/expressions/operator-expressions/compound-assignment-and-its-operand-types.md) |
| `%=`   | PercentEq   | [remainder assignment](../../statements-and-expressions/expressions/operator-expressions/compound-assignment-and-its-operand-types.md) |
| `^=`   | CaretEq     | [bitwise XOR assignment](../../statements-and-expressions/expressions/operator-expressions/compound-assignment-and-its-operand-types.md) |
| `&=`   | AndEq       | [bitwise AND assignment](../../statements-and-expressions/expressions/operator-expressions/compound-assignment-and-its-operand-types.md) |
| `\|=`  | OrEq | [bitwise OR assignment](../../statements-and-expressions/expressions/operator-expressions/compound-assignment-and-its-operand-types.md) |
| `<<=`  | ShlEq       | [shift left assignment](../../statements-and-expressions/expressions/operator-expressions/compound-assignment-and-its-operand-types.md) |
| `>>=`  | ShrEq       | [shift right assignment](../../statements-and-expressions/expressions/operator-expressions/compound-assignment-and-its-operand-types.md), [nested generics](../../items/generic-parameters/generic-parameters.md) |
| `=`    | Eq          | [assignment](../../statements-and-expressions/expressions/operator-expressions/basic-assignments.md), [let statements](../../statements-and-expressions/statements/item-and-let-declaration-statements.md), [attributes](../../attributes/attributes.md), various type definitions |
| `==`   | EqEq        | [equal](../../statements-and-expressions/expressions/operator-expressions/comparison-operators.md) |
| `!=`   | Ne          | [not equal](../../statements-and-expressions/expressions/operator-expressions/comparison-operators.md) |
| `>`    | Gt          | [greater than](../../statements-and-expressions/expressions/operator-expressions/comparison-operators.md), [generics](../../items/generic-parameters/generic-parameters.md), [paths](../../names/paths/simple-paths.md), [use bounds](../../type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md) |
| `<`    | Lt          | [less than](../../statements-and-expressions/expressions/operator-expressions/comparison-operators.md), [generics](../../items/generic-parameters/generic-parameters.md), [paths](../../names/paths/simple-paths.md), [use bounds](../../type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md) |
| `>=`   | Ge          | [greater than or equal to](../../statements-and-expressions/expressions/operator-expressions/comparison-operators.md), [generics](../../items/generic-parameters/generic-parameters.md) |
| `<=`   | Le          | [less than or equal to](../../statements-and-expressions/expressions/operator-expressions/comparison-operators.md) |
| `@`    | At          | [subpattern binding](../../patterns/identifier-pattern-bindings-and-subpatterns.md) |
| `.`    | Dot         | [field access](../../statements-and-expressions/expressions/field-access-expressions.md), [tuple index](../../statements-and-expressions/expressions/tuple-and-tuple-indexing-expressions.md), [method calls](../../statements-and-expressions/expressions/method-call-expressions.md), [await expressions](../../statements-and-expressions/expressions/await-expressions.md) |
| `..`   | DotDot      | [range expressions](../../statements-and-expressions/expressions/range-expressions.md), [struct expressions](../../statements-and-expressions/expressions/struct-expressions.md), [rest pattern](../../patterns/rest-pattern.md), [range patterns](../../patterns/range-pattern-forms-and-bounds.md), [struct patterns](../../patterns/struct-pattern-fields-and-shorthand.md) |
| `...`  | DotDotDot   | [variadic functions](../../items/external-blocks/variadic-functions.md), [range patterns](../../patterns/range-pattern-forms-and-bounds.md) |
| `..=`  | DotDotEq    | [inclusive range expressions](../../statements-and-expressions/expressions/range-expressions.md), [range patterns](../../patterns/range-pattern-forms-and-bounds.md) |
| `,`    | Comma       | various separators |
| `;`    | Semi        | terminator for various items and statements, [array expressions](../../statements-and-expressions/expressions/array-expressions.md), [array types](../../type-system/types/array-types.md) |
| `:`    | Colon       | various separators |
| `::`   | PathSep     | [path separator](../../names/paths/simple-paths.md) |
| `->`   | RArrow      | [functions](../../items/functions/functions.md), [closures](../../statements-and-expressions/expressions/closure-expressions.md), [function pointer type](../../type-system/types/function-pointer-types.md) |
| `=>`   | FatArrow    | [match arms](../../statements-and-expressions/expressions/match-expressions/scrutinee-and-arms.md), [macros](../../macros/macros-and-macro-rules-syntax.md) |
| `<-`   | LArrow      | The left arrow symbol has been unused since before Rust 1.0, but it is still treated as a single token. |
| `#`    | Pound       | [attributes](../../attributes/attributes.md), [raw string literals](../../lexical-structure/literals/raw-string-literals.md), [raw byte string literals](../../lexical-structure/literals/raw-byte-string-literals.md), [raw C string literals](../../lexical-structure/literals/raw-c-string-literals.md) |
| `$`    | Dollar      | [macros](../../macros/macros-and-macro-rules-syntax.md) |
| `?`    | Question    | [try propagation expressions](../../statements-and-expressions/expressions/operator-expressions/try-operator-on-option-result-and-control-flow.md), [relaxed trait bounds](../../type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md), [macro Kleene matcher](../../macros/repetitions.md) |
| `~`    | Tilde       | The tilde operator has been unused since before Rust 1.0, but its token may still be used. |

Source: [`syntax-index`](https://doc.rust-lang.org/1.100.1/reference/syntax-index.html#operators-and-punctuation).
