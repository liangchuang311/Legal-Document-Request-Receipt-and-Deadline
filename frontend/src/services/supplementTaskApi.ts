import apiClient from './apiClient';
import { SupplementTask } from '../types';

export const supplementTaskApi = {
  getAll: async (skip = 0, limit = 100): Promise<SupplementTask[]> => {
    const response = await apiClient.get('/supplement-tasks/', {
      params: { skip, limit },
    });
    return response.data;
  },

  getById: async (id: number): Promise<SupplementTask> => {
    const response = await apiClient.get(`/supplement-tasks/${id}`);
    return response.data;
  },

  create: async (data: Partial<SupplementTask>): Promise<SupplementTask> => {
    const response = await apiClient.post('/supplement-tasks/', data);
    return response.data;
  },

  update: async (
    id: number,
    data: Partial<SupplementTask>
  ): Promise<SupplementTask> => {
    const response = await apiClient.put(`/supplement-tasks/${id}`, data);
    return response.data;
  },

  updateStatus: async (
    id: number,
    status: string
  ): Promise<SupplementTask> => {
    const response = await apiClient.patch(`/supplement-tasks/${id}/status`, {
      status,
    });
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/supplement-tasks/${id}`);
  },
};
