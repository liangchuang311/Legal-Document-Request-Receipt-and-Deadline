import apiClient from './apiClient';
import {
  DocumentRequest,
  DocumentRequestCreate,
  DocumentRequestUpdate,
} from '../types';

export const documentRequestApi = {
  getAll: async (skip = 0, limit = 100): Promise<DocumentRequest[]> => {
    const response = await apiClient.get('/document-requests/', {
      params: { skip, limit },
    });
    return response.data;
  },

  getById: async (id: number): Promise<DocumentRequest> => {
    const response = await apiClient.get(`/document-requests/${id}`);
    return response.data;
  },

  create: async (data: DocumentRequestCreate): Promise<DocumentRequest> => {
    const response = await apiClient.post('/document-requests/', data);
    return response.data;
  },

  update: async (
    id: number,
    data: DocumentRequestUpdate
  ): Promise<DocumentRequest> => {
    const response = await apiClient.put(`/document-requests/${id}`, data);
    return response.data;
  },

  updateStatus: async (
    id: number,
    status: string
  ): Promise<DocumentRequest> => {
    const response = await apiClient.patch(`/document-requests/${id}/status`, {
      status,
    });
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/document-requests/${id}`);
  },
};
