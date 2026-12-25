# FIRST and FOLLOW, informally

r[macro.ambiguity.sets]

r[macro.ambiguity.sets.intro]
A given matcher M maps to three sets: FIRST(M), LAST(M) and FOLLOW(M).

Each of the three sets is made up of tokens. FIRST(M) and LAST(M) may also contain a distinguished non-token element ε ("epsilon"), which indicates that M can match the empty fragment. (But FOLLOW(M) is always just a set of tokens.)

Informally:

r[macro.ambiguity.sets.first]

  * FIRST(M): collects the tokens potentially used first when matching a fragment to M.

r[macro.ambiguity.sets.last]

  * LAST(M): collects the tokens potentially used last when matching a fragment to M.

r[macro.ambiguity.sets.follow]

  * FOLLOW(M): the set of tokens allowed to follow immediately after some fragment matched by M.

    In other words: t ∈ FOLLOW(M) if and only if there exists (potentially empty) token sequences α, β, γ, δ where:

      * M matches β,

      * t matches γ, and

      * The concatenation α β γ δ is a parseable Rust program.

r[macro.ambiguity.sets.universe]
We use the shorthand ANYTOKEN to denote the set of all tokens (including simple NTs). For example, if any token is legal after a matcher M, then FOLLOW(M) = ANYTOKEN.

(To review one's understanding of the above informal descriptions, the reader at this point may want to jump ahead to the [examples of FIRST/LAST](examples-of-first-and-last.md#examples-of-first-and-last) before reading their formal definitions.)

Source: [`macro-ambiguity`](https://doc.rust-lang.org/1.100.1/reference/macro-ambiguity.html#first-and-follow-informally).
