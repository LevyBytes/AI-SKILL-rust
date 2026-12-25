# Well-formedness of items: item-wfck

Items are, generally speaking, "Things that get defined".
Item-wfck happens at the signature level for types and functions, methods, and definitions/implementations of traits.

```rust,ignore
// The `Vec<str>` is checked during item wfck
fn foo(_: Vec<str>) {
    // The `Vec<[u8]>` is not handled by item wfck as it's not in the signature
    let _: Vec<[u8]>
}
---
Vec<str>: Sized // Generated
Vec<[u8]>: Sized // Not done at item-wfck. Done elsewhere.
```

Item-wfck has more responsibilities than only collecting the obligations of its internal type-level terms and passing them to the trait solver.
We do not talk about all of these here, but they can be found at the individual `check_*` functions in [**the item-wfck module**](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_analysis/check/wfcheck/index.html).

## Global and trivial bounds

Trait bounds are a common Obligation.
Global and Trivial trait bounds are kinds of trait bounds where we already have enough information to determine if they are true or false.
Item-wfck is responsible for finding and checking these bounds.

- **Global bounds** are, in the old solver, post-normalization bounds that don't contain any generic parameters (like `<T>` or `'a`) or bound variables (like `for<'b>`).
- **Trivial bounds** are bounds that do not need further normalization to determine if they're well-formed or not. 

Consider the following function definition:

```rust,ignore
fn apartment_complex<T>(block: T, name: String) where String: Clone { /* ... */ }
---
String: Clone // Trivial & Global bound! There's no aliases to resolve.
// There could be bligations on T but we don't care about them here.
```

This produces a trait bound obligation `String: Clone` that is _Global_ (no generic parameters) and _Trivial_ (didn't require normalization to be well-formedness checked).
The trait solver doesn't need to be given any additional information for it to be able to make a judgment on the well-formedness of `String: Clone`.

False trivial bounds are simply trivial bounds that do not hold.
The following is a basic example:

```rust,ignore
fn apartment_simple<T>(block: T, name: String) where String: Copy { /* ... */ }
---
String: Copy // Trivial bound again, but this one is false!
```

Here we have a trivial bound that does not hold, because `String` is not `Copy`.

### Trivial bounds are not always global

Trivial Bounds are not a subset of Global Bounds.
A trivial bound that isn't Global is `for<'a> String: Clone` (trivially true, has a bound variable) or `&'a str: Copy` (trivially false, has a generic parameter).

### Item-wfck and trivial/global bounds

When checking items are well-formed we will check that there are no trivially false global bounds.

Source: [`well-formed`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/analysis/well-formed.md#well-formedness-of-items).
