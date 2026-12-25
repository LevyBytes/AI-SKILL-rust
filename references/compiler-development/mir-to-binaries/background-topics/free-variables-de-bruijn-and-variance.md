# Background terms: free and bound variables, de Bruijn indices and variance

## Background topics

This section covers a numbers of common compiler terms that arise in
this guide. We try to give the general definition while providing some
Rust-specific context.

## What is a de Bruijn Index?

[De Bruijn indices](https://en.wikipedia.org/wiki/De_Bruijn_index) are a way of representing, using only integers,
which variables are bound in which binders. They were originally invented for
use in lambda calculus evaluation (see [this Wikipedia article](https://en.wikipedia.org/wiki/De_Bruijn_index) for
more). In `rustc`, we use de Bruijn indices to [represent generic types](../../analysis/the-ty-module-representing-types/adt-representation.md).

Here is a basic example of how de Bruijn indices might be used for closures (we
don't actually do this in `rustc` though!):

```rust,ignore
|x| {
    f(x) // de Bruijn index of `x` is 1 because `x` is bound 1 level up

    |y| {
        g(x, y) // index of `x` is 2 because it is bound 2 levels up
                // index of `y` is 1 because it is bound 1 level up
    }
}
```

## What are co- and contra-variance?

Check out the subtyping chapter from the
[Rust Nomicon](../../../unsafe-rust/ownership/variance/subtyping-of-lifetimes.md).

See the [variance](../../analysis/variance/variance-inference.md) chapter of this guide for more info on how
the type checker handles variance.

## What is a "free region" or a "free variable"? What about "bound region"?

Let's describe the concepts of free vs bound in terms of program
variables, since that's the thing we're most familiar with.

- Consider this expression, which creates a closure: `|a, b| a + b`.
  Here, the `a` and `b` in `a + b` refer to the arguments that the closure will
  be given when it is called. We say that the `a` and `b` there are **bound** to
  the closure, and that the closure signature `|a, b|` is a **binder** for the
  names `a` and `b` (because any references to `a` or `b` within refer to the
  variables that it introduces).
- Consider this expression: `a + b`. In this expression, `a` and `b` refer to
  local variables that are defined *outside* of the expression. We say that
  those variables **appear free** in the expression (i.e., they are **free**,
  not **bound** (tied up)).

So there you have it: a variable "appears free" in some
expression/statement/whatever if it refers to something defined
outside of that expressions/statement/whatever. Equivalently, we can
then refer to the "free variables" of an expression – which is just
the set of variables that "appear free".

So what does this have to do with regions? Well, we can apply the
analogous concept to type and regions. For example, in the type `&'a u32`, `'a` appears free.  But in the type `for<'a> fn(&'a u32)`, it
does not.

Source: [`background`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/appendix/background.md).
