# Early vs late bound parameters

- Open when asking whether a lifetime belongs on the function item type or on its builtin `Fn*` impl. [What it means to be early bound or late bound](what-early-and-late-bound-mean.md).
- Open when a function item cannot be coerced to `for<'a> fn(&'a T)` or called with different lifetimes. [Early vs late bound: higher ranked function pointers and trait bounds](higher-ranked-function-pointers-and-bounds.md).
- Open when explicit lifetime arguments such as `foo::<'static>` are rejected or trigger a future compatibility warning. [Turbofishing: errors when naming functions with late bound lifetimes](turbofishing-late-bound-lifetimes.md).
- Open when a call passes more lifetime arguments than there are early bound parameters and gets a warning, an error or no effect. [Turbofishing: extra lifetime arguments in calls](extra-lifetime-arguments-in-calls.md).
- Open when a function item or closure type is checked against an outlives bound such as `T: 'static`. [Liveness of types with late bound parameters](liveness-of-types-with-late-bound-parameters.md).
- Open when asking why a type, const or `'a: 'a` parameter is always early bound. [Requirements for late bound: a lifetime that no where clause uses](lifetime-parameter-outside-where-clauses.md).
- Open when a lifetime appears only in a function's return type or inside an alias in its arguments. [Requirements for late bound: constrained by argument types](must-be-constrained-by-argument-types.md).
- Open when looking for the original blog posts on intermingled parameter lists, or which definitions the distinction applies to. [Early vs late bound parameters: scope of the chapter](chapter-scope-and-background-posts.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
