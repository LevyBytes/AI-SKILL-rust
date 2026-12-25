# `diagnostic_on_unknown` language feature: Edition differences

In the 2015 edition, use paths are relative to the crate root. For example, `use empty` will be resolved relative to the crate root and resolution will not encounter the `mod empty {}` declaration.

```rust,edition2015,compile_fail,E0432
#![feature(diagnostic_on_unknown)]

mod foo {
   #[diagnostic::on_unknown(message = "oh oh")]
   mod empty {}

   use empty::what;
}
```

```text
error[E0432]: unresolved import `empty`
 --> src/main.rs:9:8
  |
9 |    use empty::what;
  |        ^^^^^
  |
```

Source: [`diagnostic-on-unknown`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/diagnostic-on-unknown.html).
