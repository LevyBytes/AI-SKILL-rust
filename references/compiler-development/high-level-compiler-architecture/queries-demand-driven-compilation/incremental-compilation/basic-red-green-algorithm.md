# Incremental compilation: the basic red-green algorithm and its improvements

The incremental compilation scheme is, in essence, a surprisingly
simple extension to the overall query system.
We'll start by describing
a slightly simplified variant of the real thing – the "basic algorithm" –
and then describe some possible improvements.

## The basic algorithm

The basic algorithm is called the **red-green** algorithm[^salsa].
The high-level idea is that, after each run of the compiler, we will save the results of all
the queries that we do, as well as the **query DAG**. The
**query DAG** is a [DAG](https://en.wikipedia.org/wiki/Directed_acyclic_graph) that indexes which queries executed which other queries.
So, for example, there would be an [edge](https://en.wikipedia.org/wiki/Glossary_of_graph_theory_terms#edge) from a query Q1
to another query Q2 if computing Q1 required computing Q2 (note that
because queries cannot depend on themselves, this results in a DAG and not a general graph).

> **NOTE**: You might think of a query as simply the definition of a query.
> A thing that you can invoke, a bit like a function,
> and which either returns a cached result or actually executes the code.
>
> If that's the way you think about queries,
> it's good to know that in the following text, queries will be said to have colours.
> Keep in mind though, that here the word query also refers to a certain invocation of
> the query for a certain input. As you will read later, queries are fingerprinted based
> on their arguments. The result of a query might change when we give it one argument
> and be coloured red, while it stays the same for another argument and is thus green.
>
> In short, the word query is here not just used to mean the definition of a query,
> but also for a specific instance of that query with given arguments.

On the next run of the compiler, then, we can sometimes reuse these
query results to avoid re-executing a query.
We do this by assigning every query a **color**:

- If a query is colored **red**, that means that its result during
  this compilation has **changed** from the previous compilation.
- If a query is colored **green**, that means that its result is
  the **same** as the previous compilation.

There are two key insights here:

- First, if all the inputs to query Q are colored green, then the
  query Q **must** result in the same value as last time and hence
  need not be re-executed (or else the compiler is not deterministic).
- Second, even if some inputs to a query changes, it may be that it
  **still** produces the same result as the previous compilation.
  In particular, the query may only use part of its input.
  - Therefore, after executing a query, we always check whether it
    produced the same result as the previous time.
    **If it did,** we can still mark the query as green, and hence avoid re-executing
    dependent queries.

## Improvements to the basic algorithm

In the description of the basic algorithm, we said that at the end of
compilation we would save the results of all the queries that were performed.
In practice, this can be quite wasteful – many of those results are very cheap to recompute,
and serializing and deserializing them is not a particular win.
In practice, what we would do is to save **the hashes** of all the subqueries that we performed.
Then, in select cases, we **also** save the results.

This is why the incremental algorithm separates computing the **color** of a node,
which often does not require its value, from
computing the **result** of a node.
Computing the result is done via a simple algorithm like so:

- Check if a saved result for Q is available.
  If so, compute the color of Q.
  If Q is green, deserialize and return the saved result.
- Otherwise, execute Q.
  - We can then compare the hash of the result and color Q as green if it did not change.

## Resources

The initial design document can be found [here](https://github.com/nikomatsakis/rustc-on-demand-incremental-design-doc/blob/master/0000-rustc-on-demand-and-incremental.md), which expands
on the memoization details, provides more high-level overview and motivation for this system.

[^salsa]: I have long wanted to rename it to the Salsa algorithm, but it never caught on. -@nikomatsakis

Source: [`incremental-compilation`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/queries/incremental-compilation.md).
