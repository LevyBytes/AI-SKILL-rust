# Unstable: rustdoc options

- Open when docs built with `--no-deps` should link to docs.rs or to another address per registry. [`rustdoc-map`: links to documentation hosted elsewhere](rustdoc-map.md).
- Open when API pages should show usages found in the package's `examples`. [`-Z rustdoc-scrape-examples`: call sites as documentation](scrape-examples.md).
- Open when documentation should come out as JSON, be regenerated only when an included file changed, or build in parallel with one search index. [Unstable rustdoc features of Cargo: `--output-format`, `-Z rustdoc-depinfo` and `-Z rustdoc-mergeable-info`](output-format-depinfo-and-mergeable-info.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
