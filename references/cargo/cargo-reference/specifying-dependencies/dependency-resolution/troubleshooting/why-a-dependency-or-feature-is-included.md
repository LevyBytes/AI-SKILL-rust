# Why was a dependency included, and why was a feature on it enabled?

The following illustrates some problems you may experience, and some possible
solutions.

## Why was a dependency included?

Say you see dependency `rand` in the `cargo check` output but don't think it's needed and want to understand why it's being pulled in.

You can run

```console
$ cargo tree --workspace --target all --all-features --invert rand
rand v0.8.5
└── ...

rand v0.8.5
└── ...
```

## Why was that feature on this dependency enabled?

You might identify that it was an activated feature that caused `rand` to show up.  **To figure out which package activated the feature, you can add the `--edges features`**

```console
$ cargo tree --workspace --target all --all-features --edges features --invert rand
rand v0.8.5
└── ...

rand v0.8.5
└── ...
```

Source: [`resolver`](https://doc.rust-lang.org/1.100.1/cargo/reference/resolver.html#troubleshooting).
