# Platform Support: the three target tiers

Support for different platforms ("targets") are organized into three tiers,
each with a different set of guarantees. For more information on the policies
for targets at each tier, see the [Target Tier Policy](../tier-policy/adding-promoting-or-demoting-a-target.md).

Targets are identified by their "target triple" which is the string to inform
the compiler what kind of output should be produced.

Component availability is tracked [here](https://rust-lang.github.io/rustup-components-history/).

Support for targets can vary during their lifespan (a target con be promoted because the support
improves or can be demoted because lack of resources). Procedures for promoting and demoting targets
are documented at our [Forge documentation site](https://forge.rust-lang.org/compiler/proposals-and-stabilization.html#targets).

Source: [`platform-support`](https://doc.rust-lang.org/1.100.1/rustc/platform-support.html).
