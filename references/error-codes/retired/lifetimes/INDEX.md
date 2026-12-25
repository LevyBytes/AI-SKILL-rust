# Retired error codes: lifetimes

- Open when older compiler output shows E0495 for two lifetimes that the function needs to relate. [Retired error code E0495: a lifetime that cannot be determined](e0495.md).
- Open when older compiler output shows E0312 for a reference returned with a longer lifetime than its source. [Retired error code E0312: borrowed content with too short a lifetime](e0312.md).
- Open when older compiler output shows E0477 for a closure or type that must be `'static` and borrows something. [Retired error code E0477: a type that does not live long enough](e0477.md).
- Open when older compiler output shows E0759 for `dyn Trait` or `impl Trait` returned from borrowed data. [Retired error code E0759: a returned trait object without `'static`](e0759.md).
- Open when older compiler output shows E0772 for a method called on a borrowed `dyn Trait` that has a `'static` requirement. [Retired error code E0772: a trait object that must be `'static`](e0772.md).
- Open when older compiler output shows E0482 for a returned `impl Iterator` whose lifetime is not declared. [Retired error code E0482: a returned value that does not outlive the call](e0482.md).
- Open when older compiler output shows E0088 for a call with more lifetime arguments than the function declares. [Retired error code E0088: too many lifetime arguments](e0088.md).
- Open when older compiler output shows E0090 for a call with fewer lifetime arguments than the function declares. [Retired error code E0090: too few lifetime arguments](e0090.md).
- Open when older compiler output shows E0110 for a lifetime argument on a type that declares none. [Retired error code E0110: a lifetime on a type that takes none](e0110.md).
- Open when older compiler output shows E0263 for `<'a, 'b, 'a>` in one parameter list. [Retired error code E0263: one lifetime name declared twice](e0263.md).
- Open when older compiler output shows E0687 for an undeclared lifetime inside `fn(...)` or `Fn(...)`. [Retired error code E0687: in-band lifetimes in `fn` or `Fn` types](e0687.md).
- Open when older compiler output shows E0688 for a function that declares some lifetimes in `<...>` and leaves others in-band. [Retired error code E0688: in-band lifetimes mixed with declared ones](e0688.md).
- Open when older compiler output shows E0771 for a const parameter whose type has a lifetime other than `'static`. [Retired error code E0771: a lifetime in a const parameter](e0771.md).
- Open when older compiler output shows E0398 for the warning before Rust 1.3 changed the default bound of trait objects behind references. [Retired error code E0398: the new default object lifetime bounds](e0398.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
