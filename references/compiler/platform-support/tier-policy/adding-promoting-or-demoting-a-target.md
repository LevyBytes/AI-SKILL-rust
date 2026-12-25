# Target Tier Policy: adding a new target, promoting or demoting a target

## Table of Contents

* [General](general-rules-for-all-tiers.md)
* [Adding a new target](#adding-a-new-target)
* [Promoting or demoting a target](#promoting-or-demoting-a-target)
* [Tier 3 target policy](tier-three-approval-and-removal.md)
* [Tier 2 target policy](tier-two-approval-upkeep-and-demotion.md)
  * [Tier 2 with host tools](tier-two-with-host-tools.md)
* [Tier 1 target policy](tier-one-requirements.md)
  * [Tier 1 with host tools](tier-one-with-host-tools.md)

## Adding a new target

New targets typically start as Tier 3 and then can be promoted later.
To propose addition of a new target, open a pull request on [`rust-lang/rust`](https://github.com/rust-lang/rust):

- Copy the [Tier 3 target policy](tier-three-approval-and-removal.md) to the description
  and fill it out, see [example](https://github.com/rust-lang/rust/pull/94872).
- Add a new description for the target in `src/doc/rustc/src/platform-support`
  using the [template](https://github.com/rust-lang/rust/blob/HEAD/src/doc/rustc/src/platform-support/TEMPLATE.md).
- Add the target to the [SUMMARY.md](https://github.com/rust-lang/rust/blob/HEAD/src/doc/rustc/src/SUMMARY.md) (allows wildcards) and
  [platform-support.md](https://github.com/rust-lang/rust/blob/HEAD/src/doc/rustc/src/platform-support.md) (must name all targets verbatim).
  Link to the created description page.
- Ensure the pull request is assigned to a member of the [Rust compiler team](https://www.rust-lang.org/governance/teams/compiler) by commenting:
  ```text
  r? compiler
  ```

See also the documentation in the `rustc-dev-guide` on [adding a new target to
`rustc`](../../../compiler-development/building-and-debugging-rustc/adding-a-new-target/creating-a-target-specification.md).

Note that adding a new target that wants to support `std` would transitively
require `cc` and `libc` support. However, these would like to know about the
target from `rustc` as well. To break this cycle, you are strongly encouraged
to add a _minimal_ `#![no_core]` target spec first to teach `rustc` about the
target's existence, and add `std` support as a follow-up once you've added
support for the target in `cc` and `libc`.

## Promoting or demoting a target

Support for targets can vary during their lifespan (a target con be promoted because the support
improves or can be demoted because lack of resources). Procedures for promoting and demoting targets
are documented at our [Forge documentation site](https://forge.rust-lang.org/compiler/proposals-and-stabilization.html#targets).

Source: [`target-tier-policy`](https://doc.rust-lang.org/1.100.1/rustc/target-tier-policy.html).
