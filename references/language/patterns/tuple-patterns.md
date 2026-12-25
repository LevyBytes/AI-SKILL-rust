# Tuple patterns

r[patterns.tuple]

r[patterns.tuple.syntax]

```grammar,patterns
TuplePattern -> `(` TuplePatternItems? `)`

TuplePatternItems ->
      Pattern `,`
    | RestPattern
    | Pattern (`,` Pattern)+ `,`?
```

r[patterns.tuple.intro]
Tuple patterns match tuple values that match all criteria defined by its subpatterns. They are also used to [destructure](destructuring.md) a tuple.

r[patterns.tuple.rest-syntax]
The form `(..)` with a single [RestPattern](rest-pattern.md) is a special form that does not require a comma, and matches a tuple of any size.

r[patterns.tuple.refutable]
The tuple pattern is refutable when one of its subpatterns is refutable.

An example of using tuple patterns:

```rust
let pair = (10, "ten");
let (a, b) = pair;

assert_eq!(a, 10);
assert_eq!(b, "ten");
```

Source: [`patterns`](https://doc.rust-lang.org/1.100.1/reference/patterns.html#tuple-patterns).
