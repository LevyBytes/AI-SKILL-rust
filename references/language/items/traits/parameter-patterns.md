# Parameter patterns in trait methods

r[items.traits.params]

r[items.traits.params.patterns-no-body]
Parameters in associated functions without a body only allow [IDENTIFIER](../../lexical-structure/identifiers.md) or `_` [wild card](../../patterns/wildcard-pattern.md) patterns, as well as the form allowed by [SelfParam](../functions/functions.md). `mut` [IDENTIFIER](../../lexical-structure/identifiers.md) is currently allowed, but it is deprecated and will become a hard error in the future.

```rust
trait T {
    fn f1(&self);
    fn f2(x: Self, _: i32);
}
```

```rust,compile_fail,E0642
trait T {
    fn f2(&x: &i32); // ERROR: patterns aren't allowed in functions without bodies
}
```

r[items.traits.params.patterns-with-body]
Parameters in associated functions with a body only allow irrefutable patterns.

```rust
trait T {
    fn f1((a, b): (i32, i32)) {} // OK: is irrefutable
}
```

```rust,compile_fail,E0005
trait T {
    fn f1(123: i32) {} // ERROR: pattern is refutable
    fn f2(Some(x): Option<i32>) {} // ERROR: pattern is refutable
}
```

r[items.traits.params.pattern-required.edition2018]

> [!EDITION-2018]
> Prior to the 2018 edition, the pattern for an associated function parameter is optional:
>
> ```rust,edition2015
> // 2015 Edition
> trait T {
>     fn f(i32); // OK: parameter identifiers are not required
> }
> ```
>
> Beginning in the 2018 edition, patterns are no longer optional.

r[items.traits.params.restriction-patterns.edition2018]

> [!EDITION-2018]
> Prior to the 2018 edition, parameters in associated functions with a body are limited to the following kinds of patterns:
>
> * [IDENTIFIER](../../lexical-structure/identifiers.md)
> * `mut` [IDENTIFIER](../../lexical-structure/identifiers.md)
> * [`_`](../../patterns/wildcard-pattern.md)
> * `&` [IDENTIFIER](../../lexical-structure/identifiers.md)
> * `&&` [IDENTIFIER](../../lexical-structure/identifiers.md)
>
> ```rust,edition2015,compile_fail,E0642
> // 2015 Edition
> trait T {
>     fn f1((a, b): (i32, i32)) {} // ERROR: pattern not allowed
> }
> ```
>
> Beginning in 2018, all irrefutable patterns are allowed as described in items.traits.params.patterns-with-body.

Source: [`traits`](https://doc.rust-lang.org/1.100.1/reference/items/traits.html#parameter-patterns).
