# Queries: demand-driven compilation, invoking queries and how they execute

## Queries: demand-driven compilation

As described in [Overview of the compiler](../overview-of-the-compiler/queries-and-incremental-compilation.md), the Rust compiler
is still (as of  July 2021) transitioning from a
traditional "pass-based" setup to a "demand-driven" system.

The compiler's "query system" is the key to rustc's demand-driven organization.
Instead of entirely independent passes
(parsing, type-checking, etc.), a set of function-like *queries*
compute information about the input source.
For example,
there is a query called `type_of` that, given the [`DefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/def_id/struct.DefId.html) of
some item, will compute the type of that item and return it to you.

Query execution is *memoized*. The first time you invoke a
query, it will go do the computation, but the next time, the result is returned from a hashtable.
Moreover, query execution fits nicely into
*incremental computation*; the idea is roughly that, when you invoke a
query, the result *may* be returned to you by loading stored data from disk.[^incr-comp-detail]

When we execute a query,
we also discover (at runtime!) what other queries it depends on.
This allows us to construct a **dependency graph** of our crate,
which makes incremental computation sound.

Eventually, we want the entire compiler control-flow to be query driven.
There will effectively be one top-level query (`compile`) that will run compilation on a crate; this
will in turn demand information about that crate, starting from the *end*.

For example:

- The `compile` query might demand to get a list of codegen-units
  (i.e. modules that need to be compiled by LLVM).
- But computing the list of codegen-units would invoke some subquery
  that returns the list of all modules defined in the Rust source.
- That query in turn would invoke something asking for the HIR.
- This keeps going further and further back until we wind up doing the actual parsing.

Although this vision is not fully realized, large sections of the
compiler (for example, generating [MIR](../../source-code-representation/the-mir-mid-level-ir/introduction-and-data-types.md)) currently work exactly like this.

## Invoking queries

Invoking a query is simple.
The [`TyCtxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TyCtxt.html) ("type context") struct offers a method for each defined query.
For example, to invoke the `type_of` query, you would just do this:

```rust,ignore
let ty = tcx.type_of(some_def_id);
```

## How the compiler executes a query

So you may be wondering what happens when you invoke a query method.
The answer is that, for each query, the compiler maintains a
cache – if your query has already been executed, then, the answer is
simple: we clone the return value out of the cache and return it
(therefore, you should try to ensure that the return types of queries
are cheaply cloneable; insert an `Rc` if necessary).

## External links

Related design ideas, and tracking issues:

- Design document: [On-demand Rustc incremental design doc](https://github.com/nikomatsakis/rustc-on-demand-incremental-design-doc/blob/master/0000-rustc-on-demand-and-incremental.md)
- Tracking Issue: ["Red/Green" dependency tracking in compiler](https://github.com/rust-lang/rust/issues/42293)

More discussion and issues:

- [GitHub issue #42633](https://github.com/rust-lang/rust/issues/42633)
- [Incremental Compilation Beta](https://internals.rust-lang.org/t/incremental-compilation-beta/4721)
- [Incremental Compilation Announcement](https://blog.rust-lang.org/2016/09/08/incremental.html)

[^incr-comp-detail]: The [Incremental compilation in detail](incremental-compilation/basic-algorithm-false-positives.md) chapter gives a more in-depth description of what queries are and how they work. If you intend to write a query of your own, this is a good read.

Source: [`query`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/query.md).
