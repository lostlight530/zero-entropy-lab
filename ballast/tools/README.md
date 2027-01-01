# Ballast execution and verification tools / 研究工具

本目录是有界研究的实际生产者、检查器、复验和固定输入，不是 Zero 的原生 Kernel、生产授权器、云平台 SDK 或外部系统运行证明

- [check.py](check.py) 是现行结构合同验证器，仓库根执行 python -B ballast/tools/check.py
- [test_check.py](test_check.py) 是检查器身份和保留状态回归，不替代整树校验
- 以 experiment/research 命名的代码生产本地控制，verify/review/replay 按特定模型复验或重放；同源控制不自动具备独立来源，结果必须从实际执行收据和原始 [证据](../evidence/README.md) 或 [Daily](../records/README.md) 验证

对照现有文件名与真实记录正文的引用，下面未出现直接引用的历史工具保留原始源码，不猜测其原执行日期或外部使用情况

## 保留的生产者控制

| 保留工具 | 原件直接引用的入口（最多三个） |
| --- | --- |
| [blocked_approval_controls_2026_12_10.py](blocked_approval_controls_2026_12_10.py) | [2026-12-10](../records/2026-12-10.md) |
| [cancellation_controls_2026_12_11.py](cancellation_controls_2026_12_11.py) | [2026-12-11](../records/2026-12-11.md) |
| [experiment_actions_cancellation.js](experiment_actions_cancellation.js) | [2026-10-11](../records/2026-10-11.md) |
| [experiment_async_completion.py](experiment_async_completion.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_async_token.js](experiment_async_token.js) | [2026-10-22](../records/2026-10-22.md) |
| [experiment_azure_copy_integrity.js](experiment_azure_copy_integrity.js) | [2026-10-28](../records/2026-10-28.md) · [2026-10-28-azure-copy-merge-reconciliation](../corrections/2026-10-28-azure-copy-merge-reconciliation.md) · [2026-10-28-azure-copy-postmerge](../corrections/2026-10-28-azure-copy-postmerge.md) |
| [experiment_azure_copy_integrity_corrected.js](experiment_azure_copy_integrity_corrected.js) | [2026-10-28-azure-copy-merge-reconciliation](../corrections/2026-10-28-azure-copy-merge-reconciliation.md) · [2026-10-28-azure-copy-postmerge](../corrections/2026-10-28-azure-copy-postmerge.md) |
| [experiment_batch_partial.py](experiment_batch_partial.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_breaker_scope.py](experiment_breaker_scope.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_cached_read.py](experiment_cached_read.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_cloud_tasks_deadline.js](experiment_cloud_tasks_deadline.js) | [2026-10-29](../records/2026-10-29.md) |
| [experiment_compensation_retention.py](experiment_compensation_retention.py) | [2026-10-17](../records/2026-10-17.md) |
| [experiment_conditional_write_readback.py](experiment_conditional_write_readback.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_continue_as_new_identity.js](experiment_continue_as_new_identity.js) | [2026-10-20](../records/2026-10-20.md) |
| [experiment_cronjob_schedule_evidence.js](experiment_cronjob_schedule_evidence.js) | [2026-10-10](../records/2026-10-10.md) |
| [experiment_cross_region_prior_miss.js](experiment_cross_region_prior_miss.js) | [2026-10-19](../records/2026-10-19.md) |
| [experiment_delegated_token_exchange.js](experiment_delegated_token_exchange.js) | [2026-10-13](../records/2026-10-13.md) |
| [experiment_dual_write_atomicity.py](experiment_dual_write_atomicity.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_dynamodb_token_integrity.js](experiment_dynamodb_token_integrity.js) | [2026-11-01](../records/2026-11-01.md) |
| [experiment_endpoint_drain_integrity.js](experiment_endpoint_drain_integrity.js) | [2026-11-02](../records/2026-11-02.md) |
| [experiment_environment_oidc_authority.js](experiment_environment_oidc_authority.js) | [2026-10-12](../records/2026-10-12.md) |
| [experiment_event_delivery_identity.js](experiment_event_delivery_identity.js) | [2026-10-14](../records/2026-10-14.md) |
| [experiment_handoff_sink_boundary.py](experiment_handoff_sink_boundary.py) | [2026-10-18](../records/2026-10-18.md) |
| [experiment_job_success_boundary.py](experiment_job_success_boundary.py) | [2026-10-09](../records/2026-10-09.md) |
| [experiment_late_attempt_fencing.py](experiment_late_attempt_fencing.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_lease_fencing.py](experiment_lease_fencing.py) | [2026-08-11](../records/2026-08-11.md) |
| [experiment_outbox_offset_effect.py](experiment_outbox_offset_effect.py) | [2026-10-15](../records/2026-10-15.md) |
| [experiment_paginated_selector_2026_11_11.js](experiment_paginated_selector_2026_11_11.js) | [2026-11-11](../records/2026-11-11.md) |
| [experiment_paginated_snapshot.py](experiment_paginated_snapshot.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_parser_independence.py](experiment_parser_independence.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_postgres_slot_replay.js](experiment_postgres_slot_replay.js) | [2026-11-03](../records/2026-11-03.md) |
| [experiment_production_replay.py](experiment_production_replay.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_publish_binding.py](experiment_publish_binding.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_pubsub_ack_integrity.js](experiment_pubsub_ack_integrity.js) | [2026-10-30](../records/2026-10-30.md) |
| [experiment_queue_ack_2026_11_09_original.py](experiment_queue_ack_2026_11_09_original.py) | [2026-11-09](../records/2026-11-09.md) |
| [experiment_receipt_multiset_2026_11_10.py](experiment_receipt_multiset_2026_11_10.py) | [2026-11-10](../records/2026-11-10.md) |
| [experiment_redis_claim.js](experiment_redis_claim.js) | [2026-10-23](../records/2026-10-23.md) |
| [experiment_retention_expiry.py](experiment_retention_expiry.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_s3_multipart.js](experiment_s3_multipart.js) | [2026-10-24](../records/2026-10-24.md) |
| [experiment_saga_compensation.js](experiment_saga_compensation.js) | [2026-10-16](../records/2026-10-16.md) |
| [experiment_servicebus_integrity.js](experiment_servicebus_integrity.js) | [2026-10-31](../records/2026-10-31.md) |
| [experiment_shared_outage.py](experiment_shared_outage.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_sqs_delete_ack.js](experiment_sqs_delete_ack.js) | [2026-10-27](../records/2026-10-27.md) |
| [experiment_stepfunctions_redrive.js](experiment_stepfunctions_redrive.js) | [2026-10-21](../records/2026-10-21.md) |
| [experiment_temporal_child_close.js](experiment_temporal_child_close.js) | [2026-10-25](../records/2026-10-25.md) |
| [experiment_unknown_outcome.py](experiment_unknown_outcome.py) | [2026-07-24](../records/2026-07-24.md) |
| [experiment_workflow_update_stage.js](experiment_workflow_update_stage.js) | [2026-10-26](../records/2026-10-26.md) |
| [path_identity_controls_2026_12_12.py](path_identity_controls_2026_12_12.py) | [2026-12-12](../records/2026-12-12.md) |
| [research_actions_rerun_effect_identity_2026_11_22.js](research_actions_rerun_effect_identity_2026_11_22.js) | [2026-11-22](../records/2026-11-22.md) |
| [research_cancel_quiescence_2026_11_15.js](research_cancel_quiescence_2026_11_15.js) | [2026-11-15](../records/2026-11-15.md) |
| [research_compensation_identity_2026_11_18.js](research_compensation_identity_2026_11_18.js) | [2026-11-18](../records/2026-11-18.md) |
| [research_compensation_owner_fence_2026_11_19.js](research_compensation_owner_fence_2026_11_19.js) | [2026-11-19](../records/2026-11-19.md) |
| [research_deferred_fk_2026_12_01.py](research_deferred_fk_2026_12_01.py) | [2026-12-01](../records/2026-12-01.md) |
| [research_exact_miss_watermark_2026_11_16.js](research_exact_miss_watermark_2026_11_16.js) | [2026-11-16](../records/2026-11-16.md) |
| [research_incarnation_key_reuse_2026_11_17.js](research_incarnation_key_reuse_2026_11_17.js) | [2026-11-17](../records/2026-11-17.md) |
| [research_kafka_finalization_2026_11_28.js](research_kafka_finalization_2026_11_28.js) | [2026-11-28](../records/2026-11-28.md) |
| [research_prepared_transaction_2026_11_27.js](research_prepared_transaction_2026_11_27.js) | [2026-11-27](../records/2026-11-27.md) |
| [research_reset_cross_run_effect_2026_11_20.js](research_reset_cross_run_effect_2026_11_20.js) | [2026-11-20](../records/2026-11-20.md) |
| [research_resumable_upload_2026_11_26.js](research_resumable_upload_2026_11_26.js) | [2026-11-26](../records/2026-11-26.md) |
| [research_s3_conditional_delete_2026_11_24.js](research_s3_conditional_delete_2026_11_24.js) | [2026-11-24](../records/2026-11-24.md) |
| [research_s3_object_lock_authority_2026_11_25.js](research_s3_object_lock_authority_2026_11_25.js) | [2026-11-25](../records/2026-11-25.md) |
| [research_sqlite_deferred_fk_2026_11_29.py](research_sqlite_deferred_fk_2026_11_29.py) | [2026-11-29](../records/2026-11-29.md) |
| [research_sqlite_savepoint_2026_11_30.py](research_sqlite_savepoint_2026_11_30.py) | [2026-11-30](../records/2026-11-30.md) |
| [research_webhook_effect_identity_2026_11_21.js](research_webhook_effect_identity_2026_11_21.js) | [2026-11-21](../records/2026-11-21.md) |

## 结构验证与回归

| 保留工具 | 原件直接引用的入口（最多三个） |
| --- | --- |
| [check.py](check.py) | [2026-09-19](../records/2026-09-19.md) · [2026-11-07](../records/2026-11-07.md) · [2026-08-08](../records/2026-08-08.md) |
| [test_check.py](test_check.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |

## 历史 PowerShell 控制

| 保留工具 | 原件直接引用的入口（最多三个） |
| --- | --- |
| [experiment_false_success.ps1](experiment_false_success.ps1) | [2026-07-21](../records/2026-07-21.md) |
| [experiment_interrupted_manifest.ps1](experiment_interrupted_manifest.ps1) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [experiment_stale_replay.ps1](experiment_stale_replay.ps1) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |

## 验证、复核与重放

| 保留工具 | 原件直接引用的入口（最多三个） |
| --- | --- |
| [replay_cancellation_quiescence_2026_11_08.js](replay_cancellation_quiescence_2026_11_08.js) | [2026-11-08](../records/2026-11-08.md) |
| [replay_effect_closure_2026_11_12.js](replay_effect_closure_2026_11_12.js) | [2026-11-12](../records/2026-11-12.md) |
| [replay_handoff_2026_11_05.js](replay_handoff_2026_11_05.js) | [2026-11-05](../records/2026-11-05.md) · [2026-11-05-handoff-query-coverage-postmerge](../corrections/2026-11-05-handoff-query-coverage-postmerge.md) · [2026-11-05-handoff-case-trace-binding-postmerge](../corrections/2026-11-05-handoff-case-trace-binding-postmerge.md) |
| [replay_permission_history_2026_11_04.js](replay_permission_history_2026_11_04.js) | [2026-11-04](../records/2026-11-04.md) |
| [replay_protected_completion_2026_11_07.js](replay_protected_completion_2026_11_07.js) | [2026-11-07](../records/2026-11-07.md) |
| [replay_temporal_2026_11_06.js](replay_temporal_2026_11_06.js) | [2026-11-06](../records/2026-11-06.md) |
| [review_cancel_quiescence_2026_11_15.js](review_cancel_quiescence_2026_11_15.js) | [2026-11-15](../records/2026-11-15.md) |
| [review_cancellation_receipts_2026_11_14.js](review_cancellation_receipts_2026_11_14.js) | [2026-11-14](../records/2026-11-14.md) |
| [review_effect_set_2026_11_23.js](review_effect_set_2026_11_23.js) | [2026-11-23](../records/2026-11-23.md) |
| [review_kafka_finalization_2026_11_28.js](review_kafka_finalization_2026_11_28.js) | [2026-11-28](../records/2026-11-28.md) |
| [review_paginated_selector_2026_11_11.js](review_paginated_selector_2026_11_11.js) | [2026-11-11](../records/2026-11-11.md) |
| [review_prepared_transaction_2026_11_27.js](review_prepared_transaction_2026_11_27.js) | [2026-11-27](../records/2026-11-27.md) |
| [review_protected_completion_2026_11_07.js](review_protected_completion_2026_11_07.js) | [2026-11-07](../records/2026-11-07.md) |
| [review_queue_ack_2026_11_09.js](review_queue_ack_2026_11_09.js) | [2026-11-09](../records/2026-11-09.md) |
| [review_receipt_multiset_2026_11_10.js](review_receipt_multiset_2026_11_10.js) | [2026-11-10](../records/2026-11-10.md) |
| [review_s3_conditional_delete_2026_11_24.js](review_s3_conditional_delete_2026_11_24.js) | [2026-11-24](../records/2026-11-24.md) |
| [review_sqlite_savepoint_2026_11_30.py](review_sqlite_savepoint_2026_11_30.py) | [2026-11-30](../records/2026-11-30.md) |
| [review_temporal_2026_11_06.js](review_temporal_2026_11_06.js) | [2026-11-06](../records/2026-11-06.md) |
| [rollover_replay_2026_10_20.js](rollover_replay_2026_10_20.js) | [2026-10-20](../records/2026-10-20.md) |
| [verify_actions_cancellation.js](verify_actions_cancellation.js) | [2026-10-11](../records/2026-10-11.md) |
| [verify_async_completion.py](verify_async_completion.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [verify_async_token.js](verify_async_token.js) | [2026-10-22](../records/2026-10-22.md) |
| [verify_azure_copy_integrity.js](verify_azure_copy_integrity.js) | [2026-10-28](../records/2026-10-28.md) · [2026-10-28-azure-copy-merge-reconciliation](../corrections/2026-10-28-azure-copy-merge-reconciliation.md) · [2026-10-28-azure-copy-postmerge](../corrections/2026-10-28-azure-copy-postmerge.md) |
| [verify_azure_copy_integrity_corrected.js](verify_azure_copy_integrity_corrected.js) | [2026-10-28-azure-copy-postmerge](../corrections/2026-10-28-azure-copy-postmerge.md) |
| [verify_batch_partial.py](verify_batch_partial.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [verify_breaker_scope.py](verify_breaker_scope.py) | [2026-07-26](../records/2026-07-26.md) |
| [verify_cached_read.py](verify_cached_read.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [verify_cancellation_quiescence_2026_11_08.js](verify_cancellation_quiescence_2026_11_08.js) | [2026-11-08](../records/2026-11-08.md) |
| [verify_cloud_tasks_deadline.js](verify_cloud_tasks_deadline.js) | [2026-10-29](../records/2026-10-29.md) |
| [verify_compensation_retention.py](verify_compensation_retention.py) | [2026-10-17](../records/2026-10-17.md) |
| [verify_conditional_write_readback.py](verify_conditional_write_readback.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [verify_continue_as_new_identity.js](verify_continue_as_new_identity.js) | [2026-10-20](../records/2026-10-20.md) |
| [verify_cronjob_schedule_evidence.js](verify_cronjob_schedule_evidence.js) | [2026-10-10](../records/2026-10-10.md) |
| [verify_cross_region_prior_miss.js](verify_cross_region_prior_miss.js) | [2026-10-19](../records/2026-10-19.md) |
| [verify_delegated_token_exchange.js](verify_delegated_token_exchange.js) | [2026-10-13](../records/2026-10-13.md) |
| [verify_dual_write_atomicity.py](verify_dual_write_atomicity.py) | [2026-07-30](../records/2026-07-30.md) |
| [verify_dynamodb_token_integrity.js](verify_dynamodb_token_integrity.js) | [2026-11-01](../records/2026-11-01.md) |
| [verify_endpoint_drain_integrity.js](verify_endpoint_drain_integrity.js) | [2026-11-02](../records/2026-11-02.md) |
| [verify_environment_oidc_authority.js](verify_environment_oidc_authority.js) | [2026-10-12](../records/2026-10-12.md) |
| [verify_event_delivery_identity.js](verify_event_delivery_identity.js) | [2026-10-14](../records/2026-10-14.md) |
| [verify_handoff_2026_11_05.js](verify_handoff_2026_11_05.js) | [2026-11-05](../records/2026-11-05.md) · [2026-11-05-handoff-query-coverage-postmerge](../corrections/2026-11-05-handoff-query-coverage-postmerge.md) · [2026-11-05-handoff-case-trace-binding-postmerge](../corrections/2026-11-05-handoff-case-trace-binding-postmerge.md) |
| [verify_handoff_case_binding_2026_11_05.js](verify_handoff_case_binding_2026_11_05.js) | [2026-11-05-handoff-query-coverage-postmerge](../corrections/2026-11-05-handoff-query-coverage-postmerge.md) · [2026-11-05-handoff-case-trace-binding-postmerge](../corrections/2026-11-05-handoff-case-trace-binding-postmerge.md) |
| [verify_handoff_query_coverage_2026_11_05.js](verify_handoff_query_coverage_2026_11_05.js) | [2026-11-05-handoff-query-coverage-postmerge](../corrections/2026-11-05-handoff-query-coverage-postmerge.md) |
| [verify_handoff_sink_boundary.py](verify_handoff_sink_boundary.py) | [2026-10-18](../records/2026-10-18.md) |
| [verify_job_success_boundary.js](verify_job_success_boundary.js) | [2026-10-09](../records/2026-10-09.md) |
| [verify_kafka_finalization_2026_11_28.js](verify_kafka_finalization_2026_11_28.js) | [2026-11-28](../records/2026-11-28.md) |
| [verify_late_attempt_fencing.py](verify_late_attempt_fencing.py) | [2026-07-31](../records/2026-07-31.md) |
| [verify_lease_fencing.py](verify_lease_fencing.py) | [2026-07-27](../records/2026-07-27.md) |
| [verify_outbox_offset_effect.py](verify_outbox_offset_effect.py) | [2026-10-15](../records/2026-10-15.md) |
| [verify_paginated_snapshot.py](verify_paginated_snapshot.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [verify_parser_independence.py](verify_parser_independence.py) | [2026-07-28](../records/2026-07-28.md) |
| [verify_permission_history_2026_11_04.js](verify_permission_history_2026_11_04.js) | [2026-11-04](../records/2026-11-04.md) |
| [verify_postgres_slot_replay.js](verify_postgres_slot_replay.js) | [2026-11-03](../records/2026-11-03.md) |
| [verify_prepared_transaction_2026_11_27.js](verify_prepared_transaction_2026_11_27.js) | [2026-11-27](../records/2026-11-27.md) |
| [verify_production_replay.py](verify_production_replay.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [verify_protected_completion_2026_11_07.js](verify_protected_completion_2026_11_07.js) | [2026-11-07](../records/2026-11-07.md) |
| [verify_publish_binding.py](verify_publish_binding.py) | 该源码保留；未在日期化记录的正文发现明确文件名引用 |
| [verify_pubsub_ack_integrity.js](verify_pubsub_ack_integrity.js) | [2026-10-30](../records/2026-10-30.md) |
| [verify_redis_claim.js](verify_redis_claim.js) | [2026-10-23](../records/2026-10-23.md) |
| [verify_redis_claim_controls.js](verify_redis_claim_controls.js) | [2026-10-23](../records/2026-10-23.md) |
| [verify_resumable_upload_2026_11_26.js](verify_resumable_upload_2026_11_26.js) | [2026-11-26](../records/2026-11-26.md) |
| [verify_retention_expiry.py](verify_retention_expiry.py) | [2026-07-29](../records/2026-07-29.md) |
| [verify_s3_multipart.js](verify_s3_multipart.js) | [2026-10-24](../records/2026-10-24.md) |
| [verify_s3_object_lock_authority_2026_11_25.js](verify_s3_object_lock_authority_2026_11_25.js) | [2026-11-25](../records/2026-11-25.md) |
| [verify_saga_compensation.js](verify_saga_compensation.js) | [2026-10-16](../records/2026-10-16.md) |
| [verify_servicebus_integrity.js](verify_servicebus_integrity.js) | [2026-10-31](../records/2026-10-31.md) |
| [verify_shared_outage.py](verify_shared_outage.py) | [2026-07-25](../records/2026-07-25.md) |
| [verify_sqlite_deferred_fk_2026_11_29.py](verify_sqlite_deferred_fk_2026_11_29.py) | [2026-11-29](../records/2026-11-29.md) |
| [verify_sqlite_savepoint_2026_11_30.py](verify_sqlite_savepoint_2026_11_30.py) | [2026-11-30](../records/2026-11-30.md) |
| [verify_sqs_delete_ack.js](verify_sqs_delete_ack.js) | [2026-10-27](../records/2026-10-27.md) |
| [verify_stepfunctions_redrive.js](verify_stepfunctions_redrive.js) | [2026-10-21](../records/2026-10-21.md) |
| [verify_temporal_2026_11_06.js](verify_temporal_2026_11_06.js) | [2026-11-06](../records/2026-11-06.md) |
| [verify_temporal_child_close.js](verify_temporal_child_close.js) | [2026-10-25](../records/2026-10-25.md) |
| [verify_unknown_outcome.py](verify_unknown_outcome.py) | [2026-07-24](../records/2026-07-24.md) |
| [verify_workflow_update_stage.js](verify_workflow_update_stage.js) | [2026-10-26](../records/2026-10-26.md) |

## 固定输入与解包

| 保留工具 | 原件直接引用的入口（最多三个） |
| --- | --- |
| [rollover_scenarios_2026_10_20.json](rollover_scenarios_2026_10_20.json) | [2026-10-20](../records/2026-10-20.md) |
| [unpack_handoff_research.py](unpack_handoff_research.py) | [2026-10-18](../records/2026-10-18.md) |

只在实际方法变化、运行控制、回归或有证据支持的修证需要时增补工具；不重写历史工具以伪装原执行，依据 [METHOD](../METHOD.md) 与 [修证目录](../corrections/README.md)
