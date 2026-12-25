# Lints of Cargo: configuring Cargo lints and lint groups

## Lints

> [!NOTE]
> This chapter is about lints emitted by `cargo` itself.

## Configuring Cargo lints

Cargo lints can be configured in the `[lints.cargo]` table of the `Cargo.toml` manifest.
The key is the lint name without the `cargo::` prefix.
For example:

```toml
[lints.cargo]
unused_dependencies = "deny"
```

See [the `[lints]` section](../the-manifest-format/lints-section.md#the-lints-section)
for details about lint levels and priorities.

## Lint groups

Cargo has the concept of a "lint group",
where you can toggle several warnings through one name.

| Group                | Description                                                                         | Default level |
|----------------------|-------------------------------------------------------------------------------------|---------------|
| `cargo::default`     | all lints that are on by default (correctness, suspicious, style, complexity, perf) | warn/deny     |
| `cargo::correctness` | code that is outright wrong or useless                                              | deny          |
| `cargo::style`       | code that should be written in a more idiomatic way                                 | warn          |
| `cargo::suspicious`  | code that is most likely wrong or useless                                           | warn          |
| `cargo::pedantic`    | lints which are rather strict or have occasional false positives                    | allow         |
| `cargo::restriction` | lints which prevent the use of Cargo features                                       | allow         |

Source: [`lints`](https://doc.rust-lang.org/1.100.1/cargo/reference/lints.html).
