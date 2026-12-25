# MIR dataflow analysis: uses in rustc and a brief example

## Dataflow Analysis

If you work on the MIR, you will frequently come across various flavors of
[dataflow analysis](https://en.wikipedia.org/wiki/Data-flow_analysis#Basic_principles).
`rustc` uses dataflow to find uninitialized
variables, determine what variables are live across a generator `yield`
statement, and compute which `Place`s are borrowed at a given point in the control-flow graph.
Dataflow analysis is a fundamental concept in modern
compilers, and knowledge of the subject will be helpful to prospective contributors.

However, this documentation is not a general introduction to dataflow analysis.
It is merely a description of the framework used to define these analyses in `rustc`.
It assumes that the reader is familiar with the core ideas as well as
some basic terminology, such as "transfer function", "fixpoint" and "lattice".
If you're unfamiliar with these terms, or if you want a quick refresher,
[*Static Program Analysis*](https://cs.au.dk/~amoeller/spa/) is an excellent and freely available textbook.
For those who prefer audiovisual learning, we previously recommended a series of short lectures
by the Goethe University Frankfurt on YouTube, but it has since been deleted.
See [this PR](https://github.com/rust-lang/rustc-dev-guide/pull/1295) for the context and [this comment](https://github.com/rust-lang/rustc-dev-guide/pull/1295#issuecomment-1118131294)
for the alternative lectures.

## A Brief Example

This section provides a brief example of a simple data-flow analysis at a high level.
It doesn't explain everything you need to know, but hopefully it will
make the rest of this page clearer.

Let's say we want to do a simple analysis to find if `mem::transmute` may have
been called by a certain point in the program.
Our analysis domain will just be a `bool` that records whether `transmute` has been called so far.
The bottom value will be `false`, since by default `transmute` has not been called.
The top value will be `true`, since our analysis is done as soon as we determine that
`transmute` has been called. Our join operator will just be the boolean OR (`||`)
operator.
We use OR and not AND because of this case:

```rust
# unsafe fn example(some_cond: bool) {
let x = if some_cond {
    std::mem::transmute::<i32, u32>(0_i32) // transmute was called!
} else {
    1_u32 // transmute was not called
};

// Has transmute been called by this point? We conservatively approximate that
// as yes, and that is why we use the OR operator.
println!("x: {}", x);
# }
```

Source: [`dataflow`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/mir/dataflow.md).
