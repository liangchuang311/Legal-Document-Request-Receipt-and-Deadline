import apiClient from './apiClient';
import { TransferRecord } from '../types';

export const transferRecordApi = {
  getAll: async (skip = 0, limit = 100): Promise<TransferRecord[]> => {
    const response = await apiClient.get('/transfer-records/', {
      params: { skip, limit },
    });
    return response.data;
  },

  getById: async (id: number): Promise<TransferRecord> => {
    const response = await apiClient.get(`/transfer-records/${id}`);
    return response.data;
  },

  create: async (data: Partial<TransferRecord>): Promise<TransferRecord> => {
    const response = await apiClient.post('/transfer-records/', data);
    return response.data;
  },

  update: async (
    id: number,
    data: Partial<TransferRecord>
  ): Promise<TransferRecord> => {
    const response = await apiClient.put(`/transfer-records/${id}`, data);
    return response.data;
  },

  updateStatus: async (
    id: number,
    status: string
  ): Promise<TransferRecord> => {
    const response = await apiClient.patch(`/transfer-records/${id}/status`, {
      status,
    });
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/transfer-records/${id}`);
  },
};
