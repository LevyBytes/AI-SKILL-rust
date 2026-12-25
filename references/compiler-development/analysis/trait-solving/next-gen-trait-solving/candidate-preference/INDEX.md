# Candidate preference

- Open when several candidates apply in `merge_trait_candidates`, including trivial `Sized` impls or trait object impls. [Candidate preference and `BuiltinImpl` candidates for `Trait` goals](builtin-impl-candidates.md).
- Open when a where-bound shadows an applicable impl and causes a region or inference error. [`ParamEnv` candidates: preference over `Impl` candidates](param-env-over-impl-candidates.md).
- Open when an associated type has both an item bound and a matching where-bound. [`ParamEnv` candidates: preference over `AliasBound` candidates](param-env-over-alias-bound-candidates.md).
- Open when a where clause without generic parameters, possibly with `'static`, changes inference or is ignored. [Global where-bounds: why they get no preference but are considered](global-where-bounds.md).
- Open when a bound on an associated type picks the target of an otherwise ambiguous call such as `into()`. [`CandidateSource::AliasBound`: guiding inference with item bounds](alias-bound-over-impl-candidates.md).
- Open when normalizing a projection whose where-bound may or may not specify the associated type. [`NormalizesTo` goals: `AliasBound` candidates and `ParamEnv` preference](normalizes-to-alias-bounds.md).
- Open when an "orphaned" or global projection bound competes with an impl during normalization. [`NormalizesTo` goals: always considering where-bounds](normalizes-to-where-bounds.md).
- Open when an associated type stays rigid although an impl defines it. [`NormalizesTo` goals: trait where-bounds shadow impls](trait-where-bounds-shadow-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
