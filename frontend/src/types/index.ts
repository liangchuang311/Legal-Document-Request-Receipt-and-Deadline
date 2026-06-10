export type StatusEnum =
  | 'pending'
  | 'in_progress'
  | 'completed'
  | 'cancelled'
  | 'blocked'
  | 'exception'
  | 'archived';

export type SourceChannelEnum =
  | 'manual'
  | 'system_import'
  | 'api'
  | 'batch';

export type RiskLevelEnum =
  | 'low'
  | 'medium'
  | 'high'
  | 'critical';

export interface DocumentRequest {
  id: number;
  code: string;
  name: string;
  status: StatusEnum;
  responsible_name: string | null;
  batch_id: number | null;
  impact_scope: string | null;
  deadline: string | null;
  description: string | null;
  created_at: string;
  updated_at: string;
}

export interface DocumentRequestCreate {
  code: string;
  name: string;
  responsible_name?: string;
  batch_id?: number;
  impact_scope?: string;
  deadline?: string;
  description?: string;
}

export interface DocumentRequestUpdate {
  name?: string;
  responsible_name?: string;
  batch_id?: number;
  impact_scope?: string;
  deadline?: string;
  description?: string;
}

export interface Deadline {
  id: number;
  code: string;
  name: string;
  status: StatusEnum;
  responsible_name: string | null;
  impact_scope: string | null;
  deadline_time: string | null;
  source_channel: SourceChannelEnum;
  created_at: string;
  updated_at: string;
}

export interface DeadlineCreate {
  code: string;
  name: string;
  responsible_name?: string;
  impact_scope?: string;
  deadline_time?: string;
  source_channel?: SourceChannelEnum;
}

export interface MaterialList {
  id: number;
  code: string;
  name: string;
  status: StatusEnum;
  responsible_name: string | null;
  deadline: string | null;
  source_channel: SourceChannelEnum;
  amount: number | null;
  quantity: number | null;
  document_request_id: number | null;
  created_at: string;
  updated_at: string;
}

export interface BusinessBackground {
  id: number;
  code: string;
  name: string;
  status: StatusEnum;
  responsible_name: string | null;
  source_channel: SourceChannelEnum;
  amount: number | null;
  version: number;
  created_at: string;
  updated_at: string;
}

export interface LegalOpinion {
  id: number;
  code: string;
  name: string;
  status: StatusEnum;
  responsible_name: string | null;
  amount: number | null;
  version: number;
  risk_level: RiskLevelEnum;
  content: string | null;
  created_at: string;
  updated_at: string;
}

export interface SupplementTask {
  id: number;
  code: string;
  name: string;
  status: StatusEnum;
  responsible_name: string | null;
  version: number;
  risk_level: RiskLevelEnum;
  conclusion: string | null;
  created_at: string;
  updated_at: string;
}

export interface TransferRecord {
  id: number;
  code: string;
  name: string;
  status: StatusEnum;
  responsible_name: string | null;
  risk_level: RiskLevelEnum;
  conclusion: string | null;
  review_comment: string | null;
  document_request_id: number | null;
  created_at: string;
  updated_at: string;
}

export interface ArchiveDirectory {
  id: number;
  code: string;
  name: string;
  status: StatusEnum;
  responsible_name: string | null;
  conclusion: string | null;
  review_comment: string | null;
  evidence_link: string | null;
  created_at: string;
  updated_at: string;
}

export interface Batch {
  id: number;
  code: string;
  name: string;
  status: StatusEnum;
  created_at: string;
  updated_at: string;
}

export interface DeadlineSnapshot {
  id: number;
  deadline_id: number;
  old_value: string | null;
  new_value: string | null;
  reason: string | null;
  reviewer_id: number | null;
  reviewer_name: string | null;
  created_at: string;
}

export interface AuditLog {
  id: number;
  entity_type: string;
  entity_id: number;
  action: string;
  old_value: string | null;
  new_value: string | null;
  operator_id: number | null;
  operator_name: string | null;
  created_at: string;
}

export interface CompletionRateResponse {
  overall_rate: number;
  document_request_score: number;
  deadline_coverage_score: number;
  material_completion_score: number;
  exception_count: number;
  breakdown: {
    total_documents: number;
    completed_documents: number;
    pending_documents: number;
    blocked_documents: number;
    total_deadlines: number;
    covered_deadlines: number;
    total_materials: number;
    completed_materials: number;
  };
}

export interface ExceptionResponse {
  has_exception: boolean;
  exception_type: string | null;
  responsible_person: string | null;
  affected_objects: string[];
  suggested_next_steps: string[];
}

export interface ImportPreviewResponse {
  valid_rows: number;
  invalid_rows: number;
  errors: Array<{ row: number; errors: string[] }>;
  warnings: Array<{ row: number; warnings: string[] }>;
}

export interface SummaryReportResponse {
  total_document_requests: number;
  pending_requests: number;
  completed_requests: number;
  exception_count: number;
  average_completion_time: number;
  completion_rate: number;
  priority_queue: Array<{
    code: string;
    name: string;
    priority: number;
    status: string;
  }>;
}

export interface User {
  id: number;
  name: string;
  email: string;
  role: string | null;
}
