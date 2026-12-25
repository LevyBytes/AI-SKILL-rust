# Updating the date lines of `CHANGELOG.md` on release day

## Update `CHANGELOG.md`

For this see the document on [how to update the changelog](when-to-update.md).

If you don't have time to do a complete changelog update right away, just update
the following parts:

- Remove the `(beta)` from the new stable version:

  ```markdown
  ## Rust 1.XX (beta) -> ## Rust 1.XX
  ```

- Update the release date line of the new stable version:

  ```markdown
  Current beta, release 20YY-MM-DD -> Current stable, released 20YY-MM-DD
  ```

- Update the release date line of the previous stable version:

  ```markdown
  Current stable, released 20YY-MM-DD -> Released 20YY-MM-DD
  ```

Source: [`release`](https://doc.rust-lang.org/1.100.1/clippy/development/infrastructure/release.html#update-changelogmd).
