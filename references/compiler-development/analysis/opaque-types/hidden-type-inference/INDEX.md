# Inferring the hidden type of `impl Trait`

- Open when starting on hidden type inference and wanting the `Seq<T>` program the other pages type check. [Inference of opaque types: the running example](running-example.md).
- Open when code outside the defining scope loops over an opaque value or checks an auto trait such as `Send`. [Type-checking `main`: a non-defining use of an opaque type](type-checking-main.md).
- Open when the final hidden type is collected from every function in the defining scope. [Opaque types within the `type_of` query](type-of-query.md).
- Open when a type relation, canonical query response or `nll_relate` registers a hidden type. [Relating an opaque type to another type: `handle_opaque_type`](relating-opaque-types.md).
- Open when `replace_opaque_types_with_inference_vars` is involved, or return sites share one inference variable. [`impl Trait` in return position: backwards compatibility hacks](backwards-compatibility-hacks.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
