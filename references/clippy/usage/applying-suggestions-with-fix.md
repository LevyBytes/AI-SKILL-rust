# Applying Clippy's suggestions with `cargo clippy --fix`

## Automatically applying Clippy suggestions

Clippy can automatically apply some lint suggestions, just like the compiler. Note that `--fix` implies
`--all-targets`, so it can fix as much code as it can.

```terminal
cargo clippy --fix
```

Source: [`usage`](https://doc.rust-lang.org/1.100.1/clippy/usage.html#automatically-applying-clippy-suggestions).
