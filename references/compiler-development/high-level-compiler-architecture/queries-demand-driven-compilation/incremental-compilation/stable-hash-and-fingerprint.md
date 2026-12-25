# Checking query results for changes: `StableHash` and `Fingerprint`s

In order to do red-green-marking we often need to check if the result of a
query has changed compared to the result it had during the previous compilation session.
There are two performance problems with this though:

- We'd like to avoid having to load the previous result from disk just for doing the comparison.
  We already computed the new result and will use that.
  Also loading a result from disk will "pollute" the interners with data that
  is unlikely to ever be used.
- We don't want to store each and every result in the on-disk cache.
  For example, it would be wasted effort to persist things to disk that are
  already available in upstream crates.

The compiler avoids these problems by using so-called `Fingerprint`s.
Each time a new query result is computed, the query engine will compute a 128 bit hash
value of the result.
We call this hash value "the `Fingerprint` of the query result".
The hashing is (and has to be) done "in a stable way".
This means that whenever something is hashed that might change in between compilation
sessions (e.g. a `DefId`), we instead hash its stable equivalent
(e.g. the corresponding `DefPath`). That's what the whole `StableHash`
infrastructure is for.
This way `Fingerprint`s computed in two different compilation sessions are still comparable.

The next step is to store these fingerprints along with the dependency graph.
This is cheap since fingerprints are just bytes to be copied.
It's also cheap to load the entire set of fingerprints together with the dependency graph.

Now, when red-green-marking reaches the point where it needs to check if a
result has changed, it can just compare the (already loaded) previous
fingerprint to the fingerprint of the new result.

This approach works rather well but it's not without flaws:

- There is a small possibility of hash collisions.
  That is, two different results could have the same fingerprint and the system would erroneously
  assume that the result hasn't changed, leading to a missed update.

  We mitigate this risk by using a high-quality hash function and a 128 bit wide hash value.
  Due to these measures the practical risk of a hash collision is negligible.

- Computing fingerprints is quite costly.
  It is the main reason why incremental
  compilation can be slower than non-incremental compilation.
  We are forced to use a good and thus expensive hash function, and we have to map things to
  their stable equivalents while doing the hashing.

Source: [`incremental-compilation-in-detail`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/queries/incremental-compilation-in-detail.md#checking-query-results-for-changes-stablehash-and-fingerprints).
