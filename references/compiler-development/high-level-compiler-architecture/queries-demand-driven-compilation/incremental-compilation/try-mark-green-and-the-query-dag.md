# The try-mark-green algorithm and the query DAG

## The try-mark-green algorithm

At the core of incremental compilation is an algorithm called "try-mark-green".
It has the job of determining the color of a given query Q (which must not have yet been executed).
In cases where Q has red inputs, determining Q's color may involve re-executing Q so that
we can compare its output, but if all of Q's inputs are green, then we
can conclude that Q must be green without re-executing it or inspecting its value at all.
In the compiler, this allows us to avoid deserializing the result from disk when we don't need it,
and in fact
enables us to sometimes skip *serializing* the result as well (see the refinements section below).

Try-mark-green works as follows:

- First check if the query Q was executed during the previous compilation.
  - If not, we can just re-execute the query as normal, and assign it the color of red.
- If yes, then load the 'dependent queries' of Q.
- If there is a saved result, then we load the `reads(Q)` vector from the query DAG.
  The "reads" is the set of queries that Q executed during its execution.
  - For each query R in `reads(Q)`, we recursively demand the color of R using try-mark-green.
    - Note: it is important that we visit each node in `reads(Q)` in same order
      as they occurred in the original compilation.
      See the section on the query DAG below.
    - If **any** of the nodes in `reads(Q)` wind up colored **red**, then Q is dirty.
      - We re-execute Q and compare the hash of its result to the hash of the
        result from the previous compilation.
      - If the hash has not changed, we can mark Q as **green** and return.
    - Otherwise, **all** of the nodes in `reads(Q)` must be **green**.
      In that case, we can color Q as **green** and return.

## The query DAG

The query DAG code is stored in [`compiler/rustc_middle/src/dep_graph`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/dep_graph/index.html).
Construction of the DAG is done by instrumenting the query execution.

One key point is that the query DAG also tracks ordering; that is, for each query Q,
we not only track the queries that Q reads;
we also track the **order** in which they were read.
This allows try-mark-green to walk those queries back in the same order.
This is important because once a subquery comes back as red,
we can no longer be sure that Q will continue
along the same path as before.
That is, imagine a query like this:

```rust,ignore
fn main_query(tcx) {
    if tcx.subquery1() {
        tcx.subquery2()
    } else {
        tcx.subquery3()
    }
}
```

Now imagine that in the first compilation, `main_query` starts by executing `subquery1`,
and this returns true.
In that case, the next query `main_query` executes will be `subquery2`, and `subquery3` will
not be executed at all.

But now imagine that in the **next** compilation, the input has
changed such that `subquery1` returns **false**. In this case, `subquery2` would never execute.
If try-mark-green were to visit `reads(main_query)` out of order,
however, it might visit `subquery2` before `subquery1`, and hence
execute it.
This can lead to ICEs and other problems in the compiler.

Source: [`incremental-compilation`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/queries/incremental-compilation.md#the-try-mark-green-algorithm).
