# Well-formedness of type-level terms: obligations

Term well-formedness checking begins with building a list of things that need to be true for a term to be well-formed.
We call these "Obligations"[^obligations].

Type-Level Terms are considered well-formed when their associated obligations are satisfied by the trait solver.

## Obligations for well-formedness

Specific obligations are things like `String: Clone`, `A: usize`, or `<T as Iterator>::Item: Debug`.

On this page we show the split between obligations and terms/items as:

```rust,ignore
<terms or items>
---
<obligations>
```

Here is an example of a well-formed type-level term:

```rust,ignore
Vec<String>
---
// Obligations to fulfill
Vec<T> where T: Sized
// Trait solver says `String: Sized` is true, so this is well-formed.
Vec<String> where String: Sized
```

When we compute the obligations for `Vec<String>`, we'll find that `Vec<T>` generates the obligation `T: Sized`.
We substitute `T` with `String` in `Vec<String>`, so we find the obligation `String: Sized` which the trait solver will determine to be satisfied.

The following **is not** well-formed:

```rust,ignore
Vec<str>
---
// Obligations to fulfill
Vec<T> where T: Sized
// Trait solver says `str: Sized` is not true, so this is not well-formed.
Vec<str> where str: Sized
```

The above computes the obligation `T: Sized`, like before, but we substitute `T` for `str` in the instance of `Vec<str>` finding the obligation `str: sized`.
This obligation will be determined by the trait solver to be _unsatisfied_.

### Determining obligations

In the compiler, obligations of terms are found through the [`obligations`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_trait_selection/traits/wf/fn.obligations.html) function in the [term well-formedness module](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_trait_selection/traits/wf/index.html).

### Other obligations

Obligations are more than just trait and const generic bounds, but we've only mentioned these specific obligations so far as they are what we care about when we do "well-formedness checking" of terms.
See: [`PredicateKind`](https://doc.rust-lang.org/beta/nightly-rustc/rustc_type_ir/predicate_kind/enum.PredicateKind.html) and [`ClauseKind`](https://doc.rust-lang.org/beta/nightly-rustc/rustc_type_ir/predicate_kind/enum.ClauseKind.html) for a full list of obligations.

## We don't need normalization (yet)

[Normalization](../aliases-and-normalization/alias-kinds-and-rigid-aliases.md) is the process of resolving [type aliases](../aliases-and-normalization/alias-kinds-and-rigid-aliases.md) into their underlying type.

A type alias is considered well-formed if its where clauses are satisfied.
The underlying type undergoes well-formedness checking at most definition and instantiation sites, but there are exceptions.

## Const generic arguments

Term well-formedness is responsible for getting "type checking" obligations of const generic terms[^tyck-const-generics].
Let's look at the following use of const generics:

```rust,ignore
fn use_const_generics<const U: usize>() { /* ... */ }
// call site
use_const_generics::<6>();
---
// call site wfck obligations
const 6: usize
```

The call site will provide us with the obligation `6: usize` during well-formedness checking.
This obligation will be passed off to the trait solver just like any trait-style obligation, as the trait solver has more responsibilities than its name suggests.

[^obligations]: These get referred to as Obligations, Requirements, or Constraints in the documentation. Preferred term is "obligations", as this matches the suffix of the type and the names of relevant functions. In future, this may be superseded by the new solver's term "Goal".
[^tyck-const-generics]: #checking-types-of-const-arguments

Source: [`well-formed`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/analysis/well-formed.md#well-formedness-of-type-level-terms).
