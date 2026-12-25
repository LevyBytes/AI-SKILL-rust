# Impl trait: syntax and limitations

## Impl trait

r[type.impl-trait]

r[type.impl-trait.syntax]

```grammar,types
ImplTraitType -> `impl` Bounds?

ImplTraitTypeOneBound -> `impl` TraitBound?
```

r[type.impl-trait.intro]
`impl Trait` provides ways to specify unnamed but concrete types that implement a specific trait. It can appear in two sorts of places: argument position (where it can act as an anonymous type parameter to functions), and return position (where it can act as an abstract return type).

```rust
trait Trait {}
# impl Trait for () {}

// argument position: anonymous type parameter
fn foo(arg: impl Trait) {
}

// return position: abstract return type
fn bar() -> impl Trait {
}
```

r[type.impl-trait.bounds]
There must be at least one trait bound, no more than one `use<..>` bound, and no more than one opt-out bound (e.g., `?Sized`).

## Limitations

r[type.impl-trait.constraint]

`impl Trait` can only appear as a parameter or return type of a non-`extern` function. It cannot be the type of a `let` binding, field type, or appear inside a type alias.

Source: [`impl-trait`](https://doc.rust-lang.org/1.100.1/reference/types/impl-trait.html).
