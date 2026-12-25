# Query modifiers: `eval_always`, `no_force`, `no_hash`, `cache_on_disk` and `feedable`

> FIXME: Make [`rustc_middle::query::modifiers`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/query/modifiers/index.html) the home for query modifier documentation,
> and migrate all other useful modifier docs there after verifying that they are still accurate.

The query system allows for applying [modifiers](../invoking-and-executing-queries.md) to queries.
These modifiers affect certain aspects of how the system treats the query with
respect to incremental compilation:

 - `eval_always` - A query with the `eval_always` attribute is re-executed
   unconditionally during incremental compilation.
   I.e.
   the system will not even try to mark the query's dep-node as green.
   This attribute has two use cases:

    - `eval_always` queries can read inputs (from files, global state, etc).
      They can also produce side effects like writing to files and changing global state.

    - Some queries are very likely to be re-evaluated because their result
      depends on the entire source code.
      In this case `eval_always` can be used
      as an optimization because the system can skip recording dependencies in
      the first place.

 - `no_force` - Never "force" the dep nodes for this query, even if the query's
   key type is recoverable.

 - `no_hash` - Applying `no_hash` to a query tells the system to not compute
   the fingerprint of the query's result.
   This has two consequences:

    - Not computing the fingerprint can save quite a bit of time because
      fingerprinting is expensive, especially for large, complex values.

    - Without the fingerprint, the system has to unconditionally assume that
      the result of the query has changed.
      As a consequence, anything depending on a `no_hash` query will always be re-executed.

   Using `no_hash` for a query can make sense in two circumstances:

    - If the result of the query is very likely to change whenever one of its
      inputs changes, e.g. a function like `|a, b, c| -> (a * b * c)`. In such
      a case recomputing the query will always yield a red node if one of the
      inputs is red so we can spare us the trouble and default to red immediately.
      A counter example would be a function like `|a| -> (a == 42)` where the
      result does not change for most changes of `a`.

    - If the result of a query is a big, monolithic collection (e.g. `index_hir`)
      and there are "projection queries" reading from that collection
      (e.g. `hir_owner`). In such a case the big collection will likely fulfill the
      condition above (any changed input means recomputing the whole collection)
      and the results of the projection queries will be hashed anyway.
      If we also hashed the collection query, it would mean that we effectively hash the same
      data twice: once when hashing the collection and another time when hashing all
      the projection query results.
      `no_hash` allows us to avoid that redundancy
      and the projection queries act as a "firewall", shielding their dependents
      from the unconditionally red `no_hash` node.

 - `cache_on_disk` - The query's return values are cached to disk, and can be
   loaded by subsequent sessions if the corresponding dep node is green.
   If the `separate_provide_extern` modifier is also present, values will only
   be cached to disk for "local" keys, because values for external crates should
   be loadable from crate metadata instead.

 - `feedable` - The query is not actually a function, but its own arena type.
   This is done to declare an arena, "feed" the information
   to store at a later point in the compilation (for example, when we actually have a
   `Crate` object available), and then retrieve it as any other crate.
   Thus, function definitions for these queries do not exist.

Source: [`incremental-compilation-in-detail`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/queries/incremental-compilation-in-detail.md#query-modifiers).
