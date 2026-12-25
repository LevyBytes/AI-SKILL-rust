# AArch64 memory tagging (MTE) intrinsics

- Open when a pointer needs a random or neighbouring logical tag, and some tags must not be chosen. [AArch64 MTE `__arm_mte_create_random_tag`, `__arm_mte_increment_tag` and `__arm_mte_exclude_tag`: tagging pointers](arm-mte-create-increment-and-exclude-tag.md).
- Open when a 16-byte granule must be given the tag of a pointer, or a pointer the tag of its memory. [AArch64 MTE `__arm_mte_set_tag` and `__arm_mte_get_tag`: allocation tags in memory](arm-mte-set-tag-and-get-tag.md).
- Open when two pointers with different tags are subtracted by address alone. [AArch64 MTE `__arm_mte_ptrdiff`: distance of tagged pointers](arm-mte-ptrdiff.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
