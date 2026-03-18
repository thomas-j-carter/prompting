# MANIFEST.md

This is the full recommended target structure.

## Repo root manifest

.
├── README.md
├── pyproject.toml
├── docs
│   ├── README.md
│   ├── DOCUMENTATION_GOVERNANCE.md
│   ├── ai
│   │   ├── README.md
│   │   ├── context
│   │   │   ├── FRAMEWORK_CONTEXT.md
│   │   │   ├── REFERENCE_IMPLEMENTATION_CONTEXT_ARDTIRE.md
│   │   │   └── REPO_STATE_SUMMARY.md
│   │   ├── prompts
│   │   │   ├── MASTER_FRAMEWORK_IMPLEMENTATION_PROMPT.md
│   │   │   ├── MASTER_PROJECT_BOOTSTRAP_PROMPT.md
│   │   │   ├── MASTER_CONTINUATION_PROMPT.md
│   │   │   └── run
│   │   │       ├── RUN_BOOTSTRAP_REFERENCE_IMPLEMENTATION.md
│   │   │       ├── RUN_COMPILE_CONTEXTS.md
│   │   │       ├── RUN_VALIDATE_FRAMEWORK.md
│   │   │       └── RUN_REFERENCE_IMPLEMENTATION_REVIEW.md
│   │   ├── tasks
│   │   │   ├── CURRENT_TASK_KERNEL.md
│   │   │   ├── CURRENT_TASK_SCHEMAS.md
│   │   │   ├── CURRENT_TASK_VALIDATORS.md
│   │   │   ├── CURRENT_TASK_COMPILER.md
│   │   │   ├── CURRENT_TASK_MODULE_SYSTEM.md
│   │   │   └── CURRENT_TASK_REFERENCE_IMPLEMENTATION.md
│   │   ├── plans
│   │   │   ├── IMPLEMENTATION_ORDER.md
│   │   │   ├── PHASE_PLAN_V1.md
│   │   │   └── PHASE_EXIT_CHECKLISTS.md
│   │   ├── handoff
│   │   │   ├── CURRENT_STATE.md
│   │   │   ├── NEXT_SESSION_HANDOFF.md
│   │   │   └── RISKS_AND_OPEN_LOOPS.md
│   │   ├── progress
│   │   │   ├── MASTER_LOG.md
│   │   │   ├── IMPLEMENTATION_STATUS.md
│   │   │   └── CHANGE_SUMMARY.md
│   │   ├── rules
│   │   │   ├── AI_RULES.md
│   │   │   ├── CONTEXT_USAGE_RULES.md
│   │   │   └── GENERATION_GUARDRAILS.md
│   │   └── tutorial
│   │       ├── AI_QUICKSTART.md
│   │       └── IDPOTENT_BUILD_TUTORIAL.md
│   └── dev
│       ├── README.md
│       ├── product
│       │   ├── framework_product_identity_v1.md
│       │   ├── framework_vision_v1.md
│       │   ├── framework_roadmap_v1.md
│       │   └── framework_scoring_rubric_v1.md
│       ├── framework
│       │   ├── kernel_spec_v1.md
│       │   ├── authority_model_v1.md
│       │   ├── required_files_contract_v1.md
│       │   ├── naming_conventions_v1.md
│       │   ├── load_order_spec_v1.md
│       │   ├── compatibility_rules_v1.md
│       │   ├── module_contract_v1.md
│       │   ├── context_loading_spec_v1.md
│       │   ├── context_compiler_spec_v1.md
│       │   ├── executable_governance_spec_v1.md
│       │   ├── project_pack_spec_v1.md
│       │   ├── runtime_state_model_v1.md
│       │   ├── docs_inventory_spec_v1.md
│       │   └── schemas_catalog_v1.md
│       ├── architecture
│       │   ├── framework_architecture_v1.md
│       │   ├── repo_topology_v1.md
│       │   ├── module_resolution_architecture_v1.md
│       │   ├── context_compiler_architecture_v1.md
│       │   ├── validator_architecture_v1.md
│       │   ├── security_architecture_v1.md
│       │   ├── trust_boundaries_v1.md
│       │   ├── observability_architecture_v1.md
│       │   └── reference_implementation_architecture_ardtire_v1.md
│       ├── reference
│       │   ├── glossary_v1.md
│       │   ├── conventions_reference_v1.md
│       │   └── module_registry_reference_v1.md
│       ├── testing
│       │   ├── testing_strategy.md
│       │   ├── validator_test_matrix_v1.md
│       │   ├── compiler_test_matrix_v1.md
│       │   └── reference_implementation_acceptance_v1.md
│       ├── deployment
│       │   ├── deployment_overview.md
│       │   └── framework_cli_distribution_v1.md
│       ├── setup
│       │   └── local_development.md
│       └── adr
│           ├── 0001-two-documentation-sets.md
│           ├── 0002-framework-kernel-is-mandatory.md
│           ├── 0003-json-manifests-and-json-schema.md
│           ├── 0004-python-cli-for-v1-kernel.md
│           └── 0005-ardtire-as-reference-implementation.md
├── .framework
│   ├── kernel.json
│   ├── docs_inventory.json
│   ├── enabled_modules.json
│   ├── module_lock.json
│   ├── project
│   │   ├── project_pack.json
│   │   ├── decisions.json
│   │   ├── open_questions.json
│   │   └── constraints.json
│   ├── context_profiles
│   │   ├── canonical.json
│   │   ├── implementation.json
│   │   ├── current_task.json
│   │   ├── handoff.json
│   │   └── slim.json
│   ├── runtime
│   │   ├── runtime_state.json
│   │   ├── current_task.json
│   │   ├── current_phase.json
│   │   ├── progress.json
│   │   ├── blockers.json
│   │   ├── handoff.json
│   │   └── session_state.json
│   └── compiled
│       └── .gitkeep
├── schemas
│   ├── kernel_config.schema.json
│   ├── docs_inventory.schema.json
│   ├── module_manifest.schema.json
│   ├── compatibility_matrix.schema.json
│   ├── project_pack.schema.json
│   ├── context_profile.schema.json
│   ├── runtime_state.schema.json
│   ├── task_state.schema.json
│   ├── handoff_state.schema.json
│   ├── decisions_register.schema.json
│   ├── open_questions.schema.json
│   └── compiled_context_manifest.schema.json
├── modules
│   ├── README.md
│   ├── core-repo-kernel
│   │   ├── module.json
│   │   ├── README.md
│   │   ├── docs
│   │   │   └── module_overview.md
│   │   ├── rules
│   │   │   └── core_rules.md
│   │   ├── prompts
│   │   │   └── module_prompt.md
│   │   └── templates
│   │       ├── docs
│   │       │   └── dev
│   │       │       └── requirements
│   │       │           └── project_context_template.md
│   │       └── .framework
│   │           └── project
│   │               └── project_pack.template.json
│   ├── methodology-tdd
│   │   ├── module.json
│   │   ├── README.md
│   │   ├── docs
│   │   │   └── module_overview.md
│   │   ├── rules
│   │   │   └── tdd_rules.md
│   │   ├── prompts
│   │   │   └── module_prompt.md
│   │   └── templates
│   │       └── docs
│   │           └── dev
│   │               └── testing
│   │                   └── tdd_test_plan_template.md
│   ├── methodology-bdd
│   │   ├── module.json
│   │   ├── README.md
│   │   ├── docs
│   │   │   └── module_overview.md
│   │   ├── rules
│   │   │   └── bdd_rules.md
│   │   ├── prompts
│   │   │   └── module_prompt.md
│   │   └── templates
│   │       └── docs
│   │           └── dev
│   │               └── requirements
│   │                   └── bdd_scenarios_template.md
│   ├── methodology-ddd
│   │   ├── module.json
│   │   ├── README.md
│   │   ├── docs
│   │   │   └── module_overview.md
│   │   ├── rules
│   │   │   └── ddd_rules.md
│   │   ├── prompts
│   │   │   └── module_prompt.md
│   │   └── templates
│   │       └── docs
│   │           └── dev
│   │               └── architecture
│   │                   └── bounded_contexts_template.md
│   ├── capability-api-first
│   │   ├── module.json
│   │   ├── README.md
│   │   ├── docs
│   │   │   └── module_overview.md
│   │   ├── rules
│   │   │   └── api_first_rules.md
│   │   └── templates
│   │       └── docs
│   │           └── dev
│   │               └── requirements
│   │                   └── api_contract_template.md
│   ├── capability-event-driven
│   │   ├── module.json
│   │   ├── README.md
│   │   ├── docs
│   │   │   └── module_overview.md
│   │   ├── rules
│   │   │   └── event_driven_rules.md
│   │   └── templates
│   │       └── docs
│   │           └── dev
│   │               └── requirements
│   │                   └── event_model_template.md
│   └── capability-web-app
│       ├── module.json
│       ├── README.md
│       ├── docs
│       │   └── module_overview.md
│       ├── rules
│       │   └── web_app_rules.md
│       └── templates
│           └── docs
│               └── dev
│                   └── architecture
│                       └── frontend_blueprint_template.md
├── src
│   └── framework_kernel
│       ├── __init__.py
│       ├── cli.py
│       ├── paths.py
│       ├── logging_utils.py
│       ├── json_io.py
│       ├── docs_inventory.py
│       ├── kernel_loader.py
│       ├── module_loader.py
│       ├── project_pack_loader.py
│       ├── context_loader.py
│       ├── context_compiler.py
│       ├── compatibility.py
│       ├── prompts.py
│       ├── runtime_state.py
│       ├── reports.py
│       ├── validators
│       │   ├── __init__.py
│       │   ├── doc_placement.py
│       │   ├── canonicality.py
│       │   ├── broken_links.py
│       │   ├── module_manifest.py
│       │   ├── required_files.py
│       │   ├── conflicts.py
│       │   ├── stale_ai_docs.py
│       │   ├── schemas.py
│       │   └── runtime_state_validator.py
│       ├── commands
│       │   ├── __init__.py
│       │   ├── validate_repo.py
│       │   ├── compile_context.py
│       │   ├── inspect_context.py
│       │   ├── list_modules.py
│       │   ├── enable_module.py
│       │   ├── scaffold_project_pack.py
│       │   ├── scaffold_module.py
│       │   ├── refresh_docs_inventory.py
│       │   └── update_runtime_state.py
│       └── templates
│           ├── kernel.json
│           ├── project_pack.json
│           ├── current_task.json
│           └── handoff.json
├── scripts
│   ├── reorganize_docs.sh
│   ├── reclassify_ai_docs.py
│   ├── rewrite_markdown_links_after_doc_reorg.py
│   ├── bootstrap_framework_repo.py
│   ├── validate_repo.py
│   ├── compile_context.py
│   ├── inspect_context.py
│   ├── enable_module.py
│   ├── scaffold_project_pack.py
│   └── refresh_docs_inventory.py
├── tests
│   ├── unit
│   │   ├── test_kernel_loader.py
│   │   ├── test_module_loader.py
│   │   ├── test_project_pack_loader.py
│   │   ├── test_context_loader.py
│   │   ├── test_context_compiler.py
│   │   ├── test_doc_placement_validator.py
│   │   ├── test_canonicality_validator.py
│   │   ├── test_broken_links_validator.py
│   │   ├── test_module_manifest_validator.py
│   │   ├── test_required_files_validator.py
│   │   ├── test_conflict_detector.py
│   │   ├── test_stale_ai_docs_detector.py
│   │   └── test_runtime_state_validator.py
│   ├── integration
│   │   ├── test_validate_repo_command.py
│   │   ├── test_compile_context_command.py
│   │   ├── test_enable_module_command.py
│   │   └── test_reference_impl_ardtire.py
│   └── fixtures
│       ├── minimal_project_repo
│       │   └── .gitkeep
│       └── ardtire_reference_repo
│           └── .gitkeep
└── examples
    └── ardtire-society-civic-digital-governance-system
        ├── README.md
        ├── project_pack.json
        ├── enabled_modules.json
        ├── docs
        │   └── dev
        │       ├── requirements
        │       │   ├── vision_v2.md
        │       │   ├── user_stories_v1.md
        │       │   ├── domain_model_v1.md
        │       │   ├── state_machines_v1.md
        │       │   ├── permissions_matrix_v1.md
        │       │   ├── api_surface_v1.md
        │       │   ├── event_model_v1.md
        │       │   └── workflow_sequences_v1.md
        │       └── architecture
        │           ├── backend_architecture_v1.md
        │           ├── service_boundaries_v1.md
        │           ├── module_responsibilities_v1.md
        │           ├── frontend_app_blueprint_v1.md
        │           └── reference_implementation_notes.md
        └── .framework
            ├── project
            │   ├── decisions.json
            │   ├── open_questions.json
            │   └── constraints.json
            ├── runtime
            │   ├── current_task.json
            │   ├── current_phase.json
            │   ├── progress.json
            │   ├── blockers.json
            │   ├── handoff.json
            │   └── session_state.json
            └── compiled
                └── .gitkeep

