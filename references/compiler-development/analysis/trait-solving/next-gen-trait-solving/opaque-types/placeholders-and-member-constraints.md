# New solver: higher ranked opaque types and member constraints

## higher ranked opaque types in their defining scope

These are not supported and trying to define them right now should always error.

FIXME: Because looking up opaque types in the opaque type storage can now unify regions,
we have to eagerly check that the opaque types does not reference placeholders. We otherwise
end up leaking placeholders.

## member constraints

The handling of member constraints does not change in the new solver. See the
[relevant existing chapter](../../../the-borrow-checker/region-inference/member-constraints/what-member-constraints-express.md) for that.

Source: [`opaque-types`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/solve/opaque-types.md#higher-ranked-opaque-types-in-their-defining-scope).
