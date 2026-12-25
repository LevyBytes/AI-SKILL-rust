# Request for stabilization: RFC, documentation PRs and report

## Request for stabilization

**NOTE**: This page is about stabilizing *language* features.
For stabilizing *library* features, see [Stabilizing a library feature](../stability-attributes/stabilizing-a-library-feature.md#stabilizing-a-library-feature).

Once an unstable feature has been well-tested with no outstanding concerns, anyone may push for its stabilization, though involving the people who have worked on it is prudent.
Follow these steps:

## Write an RFC, if needed

If the feature was part of a [lang experiment](https://lang-team.rust-lang.org/how_to/experiment.html), the lang team generally will want to first accept an RFC before stabilization.

## Documentation PRs

The feature might be documented in the [`Unstable Book`](../../../unstable-features/the-unstable-book.md), located at [`src/doc/unstable-book`](https://github.com/rust-lang/rust/tree/HEAD/src/doc/unstable-book).
Remove the page for the feature gate if it exists.
Integrate any useful parts of that documentation in other places.

Places that may need updated documentation include:

- [The Reference](https://github.com/rust-lang/reference): This must be updated, in full detail, and a member of the lang-docs team must review and approve the PR before the stabilization can be merged.
- [The Book](https://github.com/rust-lang/book): This is updated as needed.
  If you're not sure, please open an issue on this repository and it can be discussed.
- Standard library documentation: This is updated as needed.
  Language features often don't need this, but if it's a feature that changes how idiomatic examples are written, such as when `?` was added to the language, updating these in the library documentation is important.
  Review also the keyword documentation and ABI documentation in the standard library, as these sometimes need updates for language changes.
- [Rust by Example](https://github.com/rust-lang/rust-by-example): This is updated as needed.

Prepare PRs to update documentation involving this new feature for the repositories mentioned above.
Maintainers of these repositories will keep these PRs open until the whole stabilization process has completed.
Meanwhile, we can proceed to the next step.

## Write a stabilization report

Author a stabilization report using the [template found in this repository](report-template-summary-and-design.md).

The stabilization reports summarizes:

- The main design decisions and deviations since the RFC was accepted, including both decisions that were FCP'd or otherwise accepted by the language team as well as those being presented to the lang team for the first time.
    - Often, the final stabilized language feature has significant design deviations from the original RFC.
      That's OK, but these deviations must be highlighted and explained carefully.
- The work that has been done since the RFC was accepted, acknowledging the main contributors that helped drive the language feature forward.

The [*Stabilization Template*](report-template-summary-and-design.md) includes a series of questions that aim to surface connections between this feature and lang's subteams (e.g. types, opsem, lang-docs, etc.) and to identify items that are commonly overlooked.

The stabilization report is typically posted as the main comment on the stabilization PR (see the next section).

Source: [`stabilization-guide`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/stabilization-guide.md).
