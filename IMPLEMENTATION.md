# Implementation Order in which files should be written

This is the authoring order I recommend.

## Batch A — foundation of authority and structure

1. `docs/README.md`
2. `docs/DOCUMENTATION_GOVERNANCE.md`
3. `docs/dev/README.md`
4. `docs/ai/README.md`
5. `docs/dev/product/framework_product_identity_v1.md`
6. `docs/dev/product/framework_vision_v1.md`
7. `docs/dev/product/framework_roadmap_v1.md`
8. `docs/dev/product/framework_scoring_rubric_v1.md`

## Batch B — kernel contract

9. `docs/dev/framework/kernel_spec_v1.md`
10. `docs/dev/framework/authority_model_v1.md`
11. `docs/dev/framework/required_files_contract_v1.md`
12. `docs/dev/framework/naming_conventions_v1.md`
13. `docs/dev/framework/load_order_spec_v1.md`
14. `docs/dev/framework/compatibility_rules_v1.md`

## Batch C — module and project composition

15. `docs/dev/framework/module_contract_v1.md`
16. `docs/dev/framework/project_pack_spec_v1.md`
17. `docs/dev/framework/runtime_state_model_v1.md`
18. `docs/dev/framework/context_loading_spec_v1.md`
19. `docs/dev/framework/context_compiler_spec_v1.md`
20. `docs/dev/framework/executable_governance_spec_v1.md`
21. `docs/dev/framework/docs_inventory_spec_v1.md`
22. `docs/dev/framework/schemas_catalog_v1.md`

## Batch D — architecture

23. `docs/dev/architecture/framework_architecture_v1.md`
24. `docs/dev/architecture/repo_topology_v1.md`
25. `docs/dev/architecture/module_resolution_architecture_v1.md`
26. `docs/dev/architecture/context_compiler_architecture_v1.md`
27. `docs/dev/architecture/validator_architecture_v1.md`
28. `docs/dev/architecture/security_architecture_v1.md`
29. `docs/dev/architecture/trust_boundaries_v1.md`
30. `docs/dev/architecture/observability_architecture_v1.md`
31. `docs/dev/architecture/reference_implementation_architecture_ardtire_v1.md`

## Batch E — executable manifests and schemas

32. `.framework/kernel.json`
33. `.framework/project/project_pack.json`
34. `.framework/context_profiles/*.json`
35. `.framework/runtime/*.json`
36. `schemas/*.schema.json`

## Batch F — code

37. `pyproject.toml`
38. `src/framework_kernel/...`
39. `scripts/...`

## Batch G — modules

40. `modules/...`

## Batch H — tests

41. `tests/...`

## Batch I — reference implementation

42. `examples/ardtire-society-civic-digital-governance-system/...`
