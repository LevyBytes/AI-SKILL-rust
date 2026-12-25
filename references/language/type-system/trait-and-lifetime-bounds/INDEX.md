# Trait and lifetime bounds

- Open when adding `T: Trait + 'a` in a parameter list, supertrait or where clause, and asking what it permits. [Where trait and lifetime bounds are written, `?Sized` and use bounds](where-trait-and-lifetime-bounds-are-written.md).
- Open when a bound without type parameters, such as `i32: Trait`, is an error where it is written. [Bounds checked at the definition](bounds-checked-at-the-definition.md).
- Open when one reference must outlive another, or a type must not contain short borrows. [Lifetime bounds: `'a: 'b` and `T: 'a`](lifetime-bounds.md).
- Open when a closure or trait must work for every lifetime, not for one chosen by the caller. [Higher-ranked trait bounds: `for<'a>`](higher-ranked-trait-bounds.md).
- Open when `&'a T` makes `T: 'a` unnecessary, but a trait bound still has to be repeated. [Implied bounds](implied-bounds.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
