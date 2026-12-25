# Improving accuracy: the red-green algorithm

The "false positives" problem can be solved by interleaving change detection
and query re-evaluation.
Instead of walking the graph all the way to the
inputs when trying to find out if some cached result is still valid, we can
check if a result has *actually* changed after we were forced to re-evaluate it.

We call this algorithm the red-green algorithm because nodes
in the dependency graph are assigned the color green if we were able to prove
that its cached result is still valid and the color red if the result has
turned out to be different after re-evaluating it.

The meat of red-green change tracking is implemented in the try-mark-green
algorithm, that, you've guessed it, tries to mark a given node as green:

The full example is in [red-green-change-tracking-example.rs](../../../../../assets/compiler-development/red-green-change-tracking-example.rs), 66 lines. It is marked `ignore` upstream.

> NOTE:
> The actual implementation can be found in
> [`compiler/rustc_middle/src/dep_graph/graph.rs`](https://doc.rust-lang.org/nightly/nightly-rustc/src/rustc_middle/dep_graph/graph.rs.html)

By using red-green marking we can avoid the devastating cumulative effect of
having false positives during change detection.
Whenever a query is executed in incremental mode, we first check if its already green.
If not, we run `try_mark_green()` on it.
If it still isn't green after that, then we actually
invoke the query provider to re-compute the result.
Re-computing the query might
then itself involve recursively invoking more queries, which can mean we come back
to the `try_mark_green()` algorithm for the dependencies recursively.

Source: [`incremental-compilation-in-detail`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/queries/incremental-compilation-in-detail.md#improving-accuracy-the-red-green-algorithm).
