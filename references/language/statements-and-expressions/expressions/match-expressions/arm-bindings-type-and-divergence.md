# Bindings, or patterns and divergence in `match`

r[expr.match.pattern-vars]
Variables bound within the pattern are scoped to the match guard and the arm's expression.

r[expr.match.pattern-var-binding]
The [binding mode](../../../patterns/binding-modes.md) (move, copy, or reference) depends on the pattern.

r[expr.match.or-pattern]
Multiple match patterns may be joined with the `|` operator. Each pattern will be tested in left-to-right sequence until a successful match is found.

```rust
let x = 9;
let message = match x {
    0 | 1  => "not many",
    2 ..= 9 => "a few",
    _      => "lots"
};

assert_eq!(message, "a few");

// Demonstration of pattern match order.
struct S(i32, i32);

match S(1, 2) {
    S(z @ 1, _) | S(_, z @ 2) => assert_eq!(z, 1),
    _ => panic!(),
}
```

> [!NOTE]
> The `2..=9` is a [Range Pattern](../../../patterns/range-pattern-forms-and-bounds.md), not a [Range Expression](../range-expressions.md). Thus, only those types of ranges supported by range patterns can be used in match arms.

r[expr.match.or-patterns-restriction]
Every binding in each `|` separated pattern must appear in all of the patterns in the arm.

r[expr.match.binding-restriction]
Every binding of the same name must have the same type, and have the same binding mode.

r[expr.match.type]
The type of the overall `match` expression is the [least upper bound](../../../type-system/type-coercions/least-upper-bound-coercions.md) of the individual match arms.

r[expr.match.empty]
If there are no match arms, then the `match` expression is [diverging](../../../type-system/divergence.md) and the type is [`!`](../../../type-system/types/never-type.md).

> [!EXAMPLE]
> ```rust
> enum Empty {}
>
> fn diverging_match_no_arms(e: Empty) -> ! {
>     match e {}
> }
> ```

r[expr.match.diverging]
If either the scrutinee expression or all of the match arms diverge, then the entire `match` expression also diverges.

Source: [`match-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/match-expr.html).
