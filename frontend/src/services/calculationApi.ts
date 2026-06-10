import apiClient from './apiClient';
import {
  CompletionRateResponse,
  ExceptionResponse,
  ImportPreviewResponse,
  SummaryReportResponse,
  AuditLog,
} from '../types';

export const calculationApi = {
  getCompletionRate: async (): Promise<CompletionRateResponse> => {
    const response = await apiClient.get('/calculate/completion-rate');
    return response.data;
  },

  checkMaterialException: async (
    documentRequestId?: number
  ): Promise<ExceptionResponse> => {
    const response = await apiClient.get('/calculate/material-exception', {
      params: documentRequestId ? { document_request_id: documentRequestId } : {},
    });
    return response.data;
  },

  checkBatchConflicts: async (batchId: number): Promise<ExceptionResponse> => {
    const response = await apiClient.get(
      `/calculate/batch-conflicts/${batchId}`
    );
    return response.data;
  },

  previewImport: async (data: unknown[]): Promise<ImportPreviewResponse> => {
    const response = await apiClient.post('/calculate/import-preview', data);
    return response.data;
  },

  getSummary: async (): Promise<SummaryReportResponse> => {
    const response = await apiClient.get('/calculate/summary');
    return response.data;
  },
};

export const auditLogApi = {
  getAll: async (skip = 0, limit = 100): Promise<AuditLog[]> => {
    const response = await apiClient.get('/audit-logs/', {
      params: { skip, limit },
    });
    return response.data;
  },

  getByEntity: async (
    entityType: string,
    entityId: number
  ): Promise<AuditLog[]> => {
    const response = await apiClient.get(
      `/audit-logs/${entityType}/${entityId}`
    );
    return response.data;
  },
};
