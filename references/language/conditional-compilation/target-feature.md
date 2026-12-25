# `target_feature` as a configuration option

r[cfg.target_feature]

r[cfg.target_feature.def]
Key-value option set for each platform feature available for the current compilation target.

r[cfg.target_feature.values]
Example values:

* `"avx"`
* `"avx2"`
* `"crt-static"`
* `"rdrand"`
* `"sse"`
* `"sse2"`
* `"sse4.1"`

See the [`target_feature` attribute](../attributes/code-generation/target-features/the-target-feature-attribute.md#the-target_feature-attribute) for more details on the available features.

r[cfg.target_feature.crt_static]
An additional feature of `crt-static` is available to the `target_feature` option to indicate that a [static C runtime](../static-and-dynamic-c-runtimes.md) is available.

Source: [`conditional-compilation`](https://doc.rust-lang.org/1.100.1/reference/conditional-compilation.html#target_feature).
