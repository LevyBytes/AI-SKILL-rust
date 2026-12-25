# Grouped patterns

r[patterns.paren]

r[patterns.paren.syntax]

```grammar,patterns
GroupedPattern -> `(` Pattern `)`
```

r[patterns.paren.intro]
Enclosing a pattern in parentheses can be used to explicitly control the precedence of compound patterns. For example, a reference pattern next to a range pattern such as `&0..=5` is ambiguous and is not allowed, but can be expressed with parentheses.

```rust
let int_reference = &3;
match int_reference {
    &(0..=5) => (),
    _ => (),
}
```

Source: [`patterns`](https://doc.rust-lang.org/1.100.1/reference/patterns.html#grouped-patterns).
