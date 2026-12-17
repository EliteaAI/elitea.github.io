# Deleted media

Media files deleted from `docs/img/` during the restructure, by batch. Every file can be restored from the commit given for its batch.

## How to restore a file

```
git checkout <restore-from commit> -- "docs/img/<path>"
```

To restore a whole folder, give the folder path instead.

## Summary

| Date | Files | Size | Reason | Restore from |
|---|---|---|---|---|
| 2026-12-11 | 240 | 52.5 MB | unused: no page referenced them | `e01bc6f` |
| 2026-12-14 | 8 | 4.0 MB | replaced in the SharePoint toolkit update (PR #242) | `b44a633` |
| 2026-12-17 | 65 | 18.6 MB | removed with the deleted quick start and onboarding pages | `5be1f9a` |

**Total: 313 files, 75.1 MB.**

## 2026-12-11: unused: no page referenced them

240 files. Restore from `e01bc6f`.

<details><summary>Files</summary>

| File | Size |
|---|---|
| `docs/img/archive/datasources/Datasources-Executing_Published_Datasource.png` | 124 KB |
| `docs/img/archive/extensions/chat/.png` | 152 KB |
| `docs/img/archive/extensions/chat/IJ-AlitaChat_Agent.png` | 18 KB |
| `docs/img/archive/extensions/chat/IJ-AlitaChat_Buttons.png` | 33 KB |
| `docs/img/archive/extensions/chat/IJ-AlitaChat_Datasource.png` | 20 KB |
| `docs/img/archive/extensions/chat/IJ-AlitaChat_Install.png` | 168 KB |
| `docs/img/archive/extensions/chat/IJ-AlitaChat_Native.png` | 66 KB |
| `docs/img/archive/extensions/chat/IJ-AlitaChat_Prompt_Select.png` | 25 KB |
| `docs/img/archive/extensions/chat/IJ-AlitaChat_Prompt_Variable.png` | 31 KB |
| `docs/img/archive/extensions/chat/IJ-AlitaChat_Type.png` | 28 KB |
| `docs/img/archive/extensions/chat/VS-AlitaChat_Agent.png` | 49 KB |
| `docs/img/archive/extensions/chat/VS-AlitaChat_Buttons.png` | 93 KB |
| `docs/img/archive/extensions/chat/VS-AlitaChat_Datasource.png` | 41 KB |
| `docs/img/archive/extensions/chat/VS-AlitaChat_Install.png` | 199 KB |
| `docs/img/archive/extensions/chat/VS-AlitaChat_Prompt_Select.png` | 49 KB |
| `docs/img/archive/extensions/chat/VS-AlitaChat_Prompt_Variable.png` | 92 KB |
| `docs/img/archive/extensions/code/IJ-AlitaCode_Create_Prompt.png` | 36 KB |
| `docs/img/archive/extensions/code/IJ-AlitaCode_Edit_Prompt.png` | 19 KB |
| `docs/img/archive/extensions/code/IJ-AlitaCode_Init.png` | 73 KB |
| `docs/img/archive/extensions/code/IJ-AlitaCode_Install.png` | 194 KB |
| `docs/img/archive/extensions/code/IJ-AlitaCode_Predict(Response).png` | 227 KB |
| `docs/img/archive/extensions/code/IJ-AlitaCode_Predict.png` | 21 KB |
| `docs/img/archive/extensions/code/IJ-AlitaCode_Settings(part1).png` | 160 KB |
| `docs/img/archive/extensions/code/IJ-AlitaCode_Settings(part2).png` | 159 KB |
| `docs/img/archive/extensions/code/IJ-AlitaCode_Settings(part3).png` | 153 KB |
| `docs/img/archive/extensions/code/IJ-AlitaCode_Settings.png` | 261 KB |
| `docs/img/archive/extensions/code/IJ-AlitaCode_Sync_Prompt.png` | 279 KB |
| `docs/img/archive/extensions/code/IJ-Settings_Configuration.png` | 92 KB |
| `docs/img/archive/extensions/code/VS-AlitaCode_Create_Prompt.png` | 76 KB |
| `docs/img/archive/extensions/code/VS-AlitaCode_Init.png` | 234 KB |
| `docs/img/archive/extensions/code/VS-AlitaCode_Install.png` | 296 KB |
| `docs/img/archive/extensions/code/VS-AlitaCode_Predict(Response).png` | 322 KB |
| `docs/img/archive/extensions/code/VS-AlitaCode_Predict.png` | 165 KB |
| `docs/img/archive/extensions/code/VS-AlitaCode_Settings.png` | 101 KB |
| `docs/img/archive/extensions/code/VS-AlitaCode_Sync_Prompt.png` | 113 KB |
| `docs/img/archive/extensions/code/VS-Settings_Configuration.png` | 88 KB |
| `docs/img/archive/monitoring/treemap.png` | 50 KB |
| `docs/img/archive/pandas/create_agent.png` | 49 KB |
| `docs/img/archive/pandas/create_toolkit.png` | 13 KB |
| `docs/img/archive/pandas/toolkits.png` | 50 KB |
| `docs/img/getting-started/configure-and-use-mcp/mcp-quick-conversation.png` | 574 KB |
| `docs/img/getting-started/configure-epam-ai-dial-key/ai-providers.png` | 71 KB |
| `docs/img/getting-started/configure-epam-ai-dial-key/anthropic-configs.png` | 30 KB |
| `docs/img/getting-started/configure-epam-ai-dial-key/llm-configs.png` | 30 KB |
| `docs/img/getting-started/configure-epam-ai-dial-key/select-ai-dial.png` | 37 KB |
| `docs/img/getting-started/mcp/add-mcp-server.png` | 143 KB |
| `docs/img/getting-started/mcp/add-project-id.png` | 199 KB |
| `docs/img/getting-started/mcp/alita-mcp bootstrap.gif` | 179 KB |
| `docs/img/getting-started/mcp/alita-mcp-bootstrap-server.gif` | 106 KB |
| `docs/img/getting-started/mcp/alita-mcp-tray.png` | 26 KB |
| `docs/img/getting-started/mcp/config-file-open.png` | 71 KB |
| `docs/img/getting-started/mcp/connection status.png` | 12 KB |
| `docs/img/getting-started/mcp/install-alita-mcp.png` | 120 KB |
| `docs/img/getting-started/mcp/install-pipx.png` | 28 KB |
| `docs/img/getting-started/mcp/mcp-add-to-agent.gif` | 1,591 KB |
| `docs/img/getting-started/mcp/mcp-add-to-chat.gif` | 592 KB |
| `docs/img/getting-started/mcp/mcp-enable-toolkit.gif` | 687 KB |
| `docs/img/getting-started/mcp/mcp-tag-agent.gif` | 392 KB |
| `docs/img/getting-started/mcp/mcp-toolkit-create.gif` | 954 KB |
| `docs/img/getting-started/mcp/pipx-ensurepath.png` | 76 KB |
| `docs/img/getting-started/mcp/restart-server.gif` | 507 KB |
| `docs/img/getting-started/mcp/start-server.png` | 14 KB |
| `docs/img/getting-started/mcp/workspace.png` | 5 KB |
| `docs/img/how-tos/agents-pipelines/agent-evaluation/suite-general.png` | 31 KB |
| `docs/img/how-tos/agents-pipelines/build-agent-ai/build-ai-open.png` | 52 KB |
| `docs/img/how-tos/agents-pipelines/forking/fork-agent-detail-page.gif` | 649 KB |
| `docs/img/how-tos/agents-pipelines/pipeline-building-blocks/nodes/flow-yaml-sync.gif` | 186 KB |
| `docs/img/how-tos/agents-pipelines/pipeline-building-blocks/nodes/tool-node-add.png` | 112 KB |
| `docs/img/how-tos/agents-pipelines/pipeline-building-blocks/nodes/tool-node-interface.png` | 34 KB |
| `docs/img/how-tos/agents-pipelines/pipeline-building-blocks/pipeline-runs/completed-indicator.png` | 1 KB |
| `docs/img/how-tos/agents-pipelines/pipeline-building-blocks/pipeline-runs/error-indicator.png` | 1 KB |
| `docs/img/how-tos/agents-pipelines/pipeline-building-blocks/pipeline-runs/inprogress-indicator.png` | 1 KB |
| `docs/img/how-tos/agents-pipelines/pipeline-building-blocks/pipeline-runs/make-entrypoint.gif` | 243 KB |
| `docs/img/how-tos/agents-pipelines/pipeline-building-blocks/pipeline-runs/run-from-chat.gif` | 976 KB |
| `docs/img/how-tos/agents-pipelines/pipeline-building-blocks/pipeline-runs/states-section.png` | 48 KB |
| `docs/img/how-tos/agents-pipelines/pipeline-building-blocks/pipeline-runs/stopped-indicator.png` | 1 KB |
| `docs/img/how-tos/agents-pipelines/pipeline-llm-node-update/new-llm-node.png` | 24 KB |
| `docs/img/how-tos/agents-pipelines/pipeline-llm-node-update/old-llm-node.png` | 35 KB |
| `docs/img/how-tos/chat-conversations/add-teammates-to-conversation/add-user.gif` | 701 KB |
| `docs/img/how-tos/chat-conversations/attachments/attachment-settings-chat.png` | 44 KB |
| `docs/img/how-tos/chat-conversations/attachments/attachment-settings-chat1.png` | 12 KB |
| `docs/img/how-tos/chat-conversations/canvas-agent/canvas-agent-internal-tools.gif` | 176 KB |
| `docs/img/how-tos/chat-conversations/canvas-agent/canvas-agent-save.gif` | 169 KB |
| `docs/img/how-tos/chat-conversations/canvas-agent/euch_modules.png` | 53 KB |
| `docs/img/how-tos/chat-conversations/canvas-agent/image-analysis-badge.png` | 2 KB |
| `docs/img/how-tos/chat-conversations/canvas-agent/reasoning-badge.png` | 2 KB |
| `docs/img/how-tos/chat-conversations/canvas-in-conversation/canvas_open.png` | 200 KB |
| `docs/img/how-tos/chat-conversations/canvas-in-conversation/code.png` | 336 KB |
| `docs/img/how-tos/chat-conversations/canvas-in-conversation/mermaid.png` | 165 KB |
| `docs/img/how-tos/chat-conversations/canvas-in-conversation/table.png` | 53 KB |
| `docs/img/how-tos/chat-conversations/canvas-pipeline/canvas-pipeline-add-mcp.gif` | 145 KB |
| `docs/img/how-tos/chat-conversations/canvas-pipeline/canvas-pipeline-add-toolkit.gif` | 345 KB |
| `docs/img/how-tos/chat-conversations/canvas-pipeline/canvas-pipeline-nested-agent.gif` | 251 KB |
| `docs/img/how-tos/chat-conversations/canvas-pipeline/canvas-pipeline-nested-pipeline.gif` | 328 KB |
| `docs/img/how-tos/chat-conversations/canvas/Canvas_Edit.png` | 589 KB |
| `docs/img/how-tos/chat-conversations/canvas/canvas-agent-edit.png` | 284 KB |
| `docs/img/how-tos/chat-conversations/canvas/canvas-agent-open.png` | 311 KB |
| `docs/img/how-tos/chat-conversations/canvas/canvas-agent-toolkit.png` | 295 KB |
| `docs/img/how-tos/chat-conversations/canvas/canvas-agent-version.png` | 307 KB |
| `docs/img/how-tos/chat-conversations/canvas/canvas-create.gif` | 299 KB |
| `docs/img/how-tos/chat-conversations/canvas/canvas-open.png` | 115 KB |
| `docs/img/how-tos/chat-conversations/canvas/canvas-table-filtering.gif` | 648 KB |
| `docs/img/how-tos/chat-conversations/canvas/canvas_code.png` | 73 KB |
| `docs/img/how-tos/chat-conversations/canvas/canvas_mermaid.png` | 58 KB |
| `docs/img/how-tos/chat-conversations/canvas/canvas_table.png` | 45 KB |
| `docs/img/how-tos/chat-conversations/context-management/agent-context-budget.gif` | 991 KB |
| `docs/img/how-tos/chat-conversations/context-management/chat-context-budget.gif` | 873 KB |
| `docs/img/how-tos/chat-conversations/context-management/collapsed-view.png` | 1 KB |
| `docs/img/how-tos/chat-conversations/context-management/compact-view-agent.png` | 3 KB |
| `docs/img/how-tos/chat-conversations/context-management/compact-view.png` | 9 KB |
| `docs/img/how-tos/chat-conversations/context-management/context-managment-off.png` | 19 KB |
| `docs/img/how-tos/chat-conversations/context-management/context-strategy.png` | 10 KB |
| `docs/img/how-tos/chat-conversations/context-management/expanded-view.png` | 45 KB |
| `docs/img/how-tos/chat-conversations/context-management/overview-metrics.png` | 8 KB |
| `docs/img/how-tos/chat-conversations/context-management/pipeline-context-budget.gif` | 941 KB |
| `docs/img/how-tos/chat-conversations/context-management/summarization.png` | 20 KB |
| `docs/img/how-tos/chat-conversations/context-management/token-limit-message.png` | 8 KB |
| `docs/img/how-tos/chat-conversations/context-management/user-instruction.png` | 13 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/agent-&-pipeline-builder/enable-general.png` | 20 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/ask-user/enable-general.png` | 37 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/image-generation/agent-image-creation.gif` | 548 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/image-generation/chat-image-creation.gif` | 259 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/image-generation/image-generation-model.gif` | 602 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/planner/euch_planner-for-agent.png` | 68 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/planner/planner-create-plan.gif` | 216 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/planner/planner-enable-agent.gif` | 367 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/planner/planner-enable-chat.gif` | 276 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/project-context-builder/enable-general.png` | 41 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/python-sandbox/python-sandbox-agent.gif` | 226 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/python-sandbox/python-sandbox-chat.gif` | 258 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/skill-builder/enable-general.png` | 33 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/smart-tools-selection/smart-tools-enable-agent.gif` | 370 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/smart-tools-selection/smart-tools-enable-chat.gif` | 225 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/swarm-mode/swarm-mode-agent.gif` | 283 KB |
| `docs/img/how-tos/chat-conversations/internal-tools/swarm-mode/swarm-mode-chat.gif` | 284 KB |
| `docs/img/how-tos/chat-conversations/sensitive-action/action-modal.png` | 22 KB |
| `docs/img/how-tos/credentials-toolkits/jira_automation/manual-trigger_c.png` | 24 KB |
| `docs/img/how-tos/entity-management/organizing-entities/CardView_Add_to_Collection.png` | 180 KB |
| `docs/img/how-tos/entity-management/organizing-entities/Collection-Available_Actions.png` | 115 KB |
| `docs/img/how-tos/entity-management/organizing-entities/Collection-Create_Collection.png` | 54 KB |
| `docs/img/how-tos/entity-management/organizing-entities/Collection-Filtering.png` | 81 KB |
| `docs/img/how-tos/entity-management/organizing-entities/Collection-Publishing.png` | 142 KB |
| `docs/img/how-tos/entity-management/organizing-entities/Collections-Menu.png` | 147 KB |
| `docs/img/how-tos/entity-management/organizing-entities/TableView_Add_to_Collection.png` | 256 KB |
| `docs/img/how-tos/entity-management/publishing/Prompt-Export_Prompt_Dial.png` | 182 KB |
| `docs/img/how-tos/entity-management/publishing/Prompt-Import_Alita.png` | 193 KB |
| `docs/img/how-tos/entity-management/publishing/Prompt-Import_Dial.png` | 301 KB |
| `docs/img/how-tos/entity-management/publishing/Prompt-Publishing_Part_1.png` | 181 KB |
| `docs/img/how-tos/entity-management/search-entities/artifacts_search.png` | 162 KB |
| `docs/img/how-tos/entity-management/search-entities/tag_filtering.png` | 165 KB |
| `docs/img/how-tos/indexing/artifacts/artifacts-index-toolkits.png` | 190 KB |
| `docs/img/how-tos/indexing/artifacts/artifacts-list-toolkit.png` | 183 KB |
| `docs/img/how-tos/indexing/figma/figma-index-toolkit.png` | 199 KB |
| `docs/img/how-tos/indexing/index-test-settings.gif` | 794 KB |
| `docs/img/how-tos/indexing/indexing-from-chat.gif` | 321 KB |
| `docs/img/how-tos/indexing/jira/jira-index-toolkit.png` | 180 KB |
| `docs/img/how-tos/indexing/list-collection.gif` | 181 KB |
| `docs/img/how-tos/indexing/remove-index-tool.gif` | 198 KB |
| `docs/img/how-tos/indexing/search-index-tool.gif` | 547 KB |
| `docs/img/how-tos/indexing/stepback-search-tool.gif` | 407 KB |
| `docs/img/how-tos/indexing/testrail/testrail-list-collections.png` | 190 KB |
| `docs/img/how-tos/indexing/toolkit-config.gif` | 1,795 KB |
| `docs/img/integrations/apps/inventory/chat-tools-executed.gif` | 1,478 KB |
| `docs/img/integrations/toolkits/figma/Figma-CreateAppDetails.png` | 29 KB |
| `docs/img/integrations/toolkits/google_places/Select project.png` | 44 KB |
| `docs/img/integrations/toolkits/google_places/create_project (2).png` | 85 KB |
| `docs/img/integrations/toolkits/reportportal/ReportPortal-API_Keys.png` | 22 KB |
| `docs/img/integrations/toolkits/sonar/2025-02-24_17h10_00.png` | 6 KB |
| `docs/img/integrations/toolkits/testrail/testrail-credential-create.png` | 114 KB |
| `docs/img/menus/agents/schedule-create.png` | 50 KB |
| `docs/img/menus/applications/applications-tab.gif` | 504 KB |
| `docs/img/menus/catalog/agent-tab.png` | 29 KB |
| `docs/img/menus/catalog/catalog-filters.png` | 19 KB |
| `docs/img/menus/catalog/open-catalog.png` | 178 KB |
| `docs/img/menus/catalog/skills-tab.png` | 27 KB |
| `docs/img/menus/collections/Collections-Export_Dial.png` | 91 KB |
| `docs/img/menus/collections/Collections-Menu_Card_View.png` | 155 KB |
| `docs/img/menus/collections/Collections-Menu_Public.png` | 115 KB |
| `docs/img/menus/collections/Collections-My_Likes.png` | 54 KB |
| `docs/img/menus/collections/Collections-Prompts.png` | 84 KB |
| `docs/img/menus/profile/personalization/access-personalization.gif` | 134 KB |
| `docs/img/menus/profile/personalization/auto-sum-edit-bttn.png` | 19 KB |
| `docs/img/menus/profile/personalization/auto-sum.png` | 30 KB |
| `docs/img/menus/profile/personalization/default-context-management.png` | 11 KB |
| `docs/img/menus/profile/personalization/default-summarization.png` | 15 KB |
| `docs/img/menus/profile/personalization/euch_context-editing.png` | 11 KB |
| `docs/img/menus/profile/personalization/euch_context-management.png` | 17 KB |
| `docs/img/menus/profile/personalization/personalization-general.gif` | 1,269 KB |
| `docs/img/menus/profile/personalization/personalization-sub-section.gif` | 911 KB |
| `docs/img/menus/profile/personalization/settings-memory.png` | 67 KB |
| `docs/img/menus/profile/personalization/sound-notifications.gif` | 117 KB |
| `docs/img/menus/profile/personalization/voice-personalization.gif` | 238 KB |
| `docs/img/menus/resources/euch_version.gif` | 176 KB |
| `docs/img/menus/settings/ai-configurations/access-configurations.gif` | 165 KB |
| `docs/img/menus/settings/ai-configurations/ai-credentials.png` | 6 KB |
| `docs/img/menus/settings/ai-configurations/new-ai-credentials.gif` | 734 KB |
| `docs/img/menus/settings/ai-configurations/new-asr-model.gif` | 1,189 KB |
| `docs/img/menus/settings/ai-configurations/new-configs.png` | 57 KB |
| `docs/img/menus/settings/ai-configurations/new-embedding-model.gif` | 1,079 KB |
| `docs/img/menus/settings/ai-configurations/new-image-generation-model.gif` | 602 KB |
| `docs/img/menus/settings/ai-configurations/new-llm-model.gif` | 540 KB |
| `docs/img/menus/settings/ai-configurations/new-tts-model.gif` | 1,047 KB |
| `docs/img/menus/settings/ai-configurations/new-vector-storage.gif` | 362 KB |
| `docs/img/menus/settings/project/analytics/analytics-overview-daily.png` | 40 KB |
| `docs/img/menus/settings/project/analytics/date-presets.png` | 5 KB |
| `docs/img/menus/settings/project/analytics/euch_overview-all-cards.png` | 21 KB |
| `docs/img/menus/settings/project/project-context/project-context-open.png` | 87 KB |
| `docs/img/menus/settings/secrets/euch_create-secret.png` | 16 KB |
| `docs/img/menus/settings/secrets/euch_secrets.png` | 93 KB |
| `docs/img/menus/settings/secrets/use-secrets.gif` | 166 KB |
| `docs/img/menus/toolkits/model-settings.gif` | 744 KB |
| `docs/img/menus/toolkits/move-to-folder.png` | 9 KB |
| `docs/img/menus/toolkits/toolkit-run-history.png` | 178 KB |
| `docs/img/migration/v2.0.0/AI-Dial-credential-form.png` | 245 KB |
| `docs/img/migration/v2.0.0/AI-configuration-page.png` | 541 KB |
| `docs/img/migration/v2.0.0/Dial-home-page.png` | 295 KB |
| `docs/img/migration/v2.0.0/Dial-key-request-form.png` | 458 KB |
| `docs/img/migration/v2.0.0/Empty_function1.png` | 48 KB |
| `docs/img/migration/v2.0.0/LLM-model-creation-form.png` | 340 KB |
| `docs/img/migration/v2.0.0/LLM-model-visible-in-new-conversation.png` | 474 KB |
| `docs/img/migration/v2.0.0/agent_new.png` | 26 KB |
| `docs/img/migration/v2.0.0/broken.png` | 20 KB |
| `docs/img/migration/v2.0.0/mcp-quick-conversation.png` | 574 KB |
| `docs/img/migration/v2.0.0/mcp-tray-macos.png` | 104 KB |
| `docs/img/migration/v2.0.0/mcp-tray-terminal.png` | 6 KB |
| `docs/img/migration/v2.0.0/mcp-tray-windows.png` | 114 KB |
| `docs/img/migration/v2.0.0/mcps_creating_an_mcp.png` | 441 KB |
| `docs/img/migration/v2.0.0/mcps_test_panel.png` | 590 KB |
| `docs/img/migration/v2.0.0/project.png` | 12 KB |
| `docs/img/onboarding/model-parameters.png` | 69 KB |
| `docs/img/onboarding/toolkit-created.png` | 58 KB |
| `docs/img/onboarding/what-are-toolkits.png` | 68 KB |
| `docs/img/platform/menus/toolkits/LLM_model.png` | 20 KB |
| `docs/img/platform/menus/toolkits/config_toolkit.png` | 240 KB |
| `docs/img/platform/menus/toolkits/new_configs.png` | 96 KB |
| `docs/img/platform/menus/toolkits/new_toolkit.png` | 196 KB |
| `docs/img/platform/menus/toolkits/run_tool.png` | 29 KB |
| `docs/img/platform/menus/toolkits/select_tool.png` | 48 KB |
| `docs/img/platform/menus/toolkits/test_interface.png` | 121 KB |
| `docs/img/platform/menus/toolkits/toolkits_menu.png` | 310 KB |

</details>

## 2026-12-14: replaced in the SharePoint toolkit update (PR #242)

8 files. Restore from `b44a633`.

<details><summary>Files</summary>

| File | Size |
|---|---|
| `docs/img/toolkits/office/sharepoint_toolkit/SharePoint-AppInv_Permissions.png` | 118 KB |
| `docs/img/toolkits/office/sharepoint_toolkit/app-permission-microsoft-graph.gif` | 331 KB |
| `docs/img/toolkits/office/sharepoint_toolkit/app-permission-navigate.gif` | 393 KB |
| `docs/img/toolkits/office/sharepoint_toolkit/app-permission-sharepoint.gif` | 688 KB |
| `docs/img/toolkits/office/sharepoint_toolkit/app-registrations-configs.gif` | 270 KB |
| `docs/img/toolkits/office/sharepoint_toolkit/application-credentials.png` | 46 KB |
| `docs/img/toolkits/office/sharepoint_toolkit/new-client-secret.gif` | 308 KB |
| `docs/img/toolkits/office/sharepoint_toolkit/sharepoint-toolkit-status-bar.gif` | 1,896 KB |

</details>

## 2026-12-17: removed with the deleted quick start and onboarding pages

65 files. Restore from `5be1f9a`.

<details><summary>Files</summary>

| File | Size |
|---|---|
| `docs/img/archive/check/chat-quick-start/attach-files.gif` | 1,884 KB |
| `docs/img/archive/check/chat-quick-start/connect-toolkit.gif` | 4,689 KB |
| `docs/img/archive/check/chat-quick-start/create-agent.gif` | 1,602 KB |
| `docs/img/archive/check/chat-quick-start/first-message.gif` | 757 KB |
| `docs/img/archive/check/chat-quick-start/use-public-agents.gif` | 487 KB |
| `docs/img/archive/check/connect-toolkits-quick-start/artifact-connect.gif` | 909 KB |
| `docs/img/archive/check/onboarding-tips/add-assistants.png` | 86 KB |
| `docs/img/archive/check/onboarding-tips/add-from-panel.png` | 80 KB |
| `docs/img/archive/check/onboarding-tips/add-teammates.png` | 67 KB |
| `docs/img/archive/check/onboarding-tips/add-toolkit-to-agent.png` | 109 KB |
| `docs/img/archive/check/onboarding-tips/agent-created.png` | 66 KB |
| `docs/img/archive/check/onboarding-tips/agent-first-save.png` | 115 KB |
| `docs/img/archive/check/onboarding-tips/agent-instructions.png` | 82 KB |
| `docs/img/archive/check/onboarding-tips/agent-model-settings.png` | 112 KB |
| `docs/img/archive/check/onboarding-tips/agent-required-fields.png` | 87 KB |
| `docs/img/archive/check/onboarding-tips/agent-select-model.png` | 131 KB |
| `docs/img/archive/check/onboarding-tips/agent-starters.png` | 83 KB |
| `docs/img/archive/check/onboarding-tips/agent-welcome.png` | 81 KB |
| `docs/img/archive/check/onboarding-tips/attach-files.png` | 120 KB |
| `docs/img/archive/check/onboarding-tips/attachment-setup.png` | 84 KB |
| `docs/img/archive/check/onboarding-tips/chat-folders.png` | 73 KB |
| `docs/img/archive/check/onboarding-tips/create-agent-start.png` | 87 KB |
| `docs/img/archive/check/onboarding-tips/create-credentials.png` | 226 KB |
| `docs/img/archive/check/onboarding-tips/create-pipeline-start.png` | 80 KB |
| `docs/img/archive/check/onboarding-tips/create-toolkit-start.png` | 387 KB |
| `docs/img/archive/check/onboarding-tips/design-workflow.png` | 109 KB |
| `docs/img/archive/check/onboarding-tips/edit-agent.png` | 115 KB |
| `docs/img/archive/check/onboarding-tips/edit-in-canvas.png` | 66 KB |
| `docs/img/archive/check/onboarding-tips/enable-tools.png` | 385 KB |
| `docs/img/archive/check/onboarding-tips/first-chat.png` | 86 KB |
| `docs/img/archive/check/onboarding-tips/first-message.png` | 282 KB |
| `docs/img/archive/check/onboarding-tips/flow-editor-tab.png` | 72 KB |
| `docs/img/archive/check/onboarding-tips/mention-teammates.png` | 60 KB |
| `docs/img/archive/check/onboarding-tips/message-actions.png` | 144 KB |
| `docs/img/archive/check/onboarding-tips/message-details.png` | 200 KB |
| `docs/img/archive/check/onboarding-tips/model-selection.png` | 117 KB |
| `docs/img/archive/check/onboarding-tips/multi-assistant.png` | 73 KB |
| `docs/img/archive/check/onboarding-tips/participants-panel.png` | 69 KB |
| `docs/img/archive/check/onboarding-tips/pipeline-config.png` | 91 KB |
| `docs/img/archive/check/onboarding-tips/pipeline-model-toolkits.png` | 83 KB |
| `docs/img/archive/check/onboarding-tips/pipeline-nodes.png` | 90 KB |
| `docs/img/archive/check/onboarding-tips/pipeline-save-first.png` | 78 KB |
| `docs/img/archive/check/onboarding-tips/project-selector.png` | 68 KB |
| `docs/img/archive/check/onboarding-tips/search-conversations.png` | 68 KB |
| `docs/img/archive/check/onboarding-tips/sidebar-navigation.png` | 64 KB |
| `docs/img/archive/check/onboarding-tips/switch-assistant.png` | 83 KB |
| `docs/img/archive/check/onboarding-tips/test-agent.png` | 181 KB |
| `docs/img/archive/check/onboarding-tips/test-pipeline.png` | 56 KB |
| `docs/img/archive/check/onboarding-tips/toolkit-configuration.png` | 340 KB |
| `docs/img/archive/check/onboarding-tips/toolkit-in-chat.png` | 434 KB |
| `docs/img/archive/check/onboarding-tips/toolkit-types.png` | 339 KB |
| `docs/img/archive/check/onboarding-tips/welcome-interface.png` | 280 KB |
| `docs/img/archive/check/onboarding-tips/what-are-agents.png` | 80 KB |
| `docs/img/archive/check/onboarding-tips/what-are-pipelines.png` | 58 KB |
| `docs/img/getting-started/quick-start/agent.png` | 283 KB |
| `docs/img/getting-started/quick-start/chat.png` | 246 KB |
| `docs/img/getting-started/quick-start/credentials.png` | 208 KB |
| `docs/img/getting-started/quick-start/pipeline.png` | 270 KB |
| `docs/img/getting-started/quick-start/project.png` | 12 KB |
| `docs/img/getting-started/quick-start/secret.png` | 95 KB |
| `docs/img/getting-started/quick-start/token.png` | 98 KB |
| `docs/img/getting-started/quick-start/toolkit.png` | 187 KB |
| `docs/img/getting-started/very-quick-start/quick-conversation.png` | 327 KB |
| `docs/img/getting-started/very-quick-start/quick-cred.png` | 102 KB |
| `docs/img/getting-started/very-quick-start/quick-toolkit.png` | 95 KB |

</details>
