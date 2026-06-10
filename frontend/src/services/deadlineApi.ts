import apiClient from './apiClient';
import {
  Deadline,
  DeadlineCreate,
  DeadlineSnapshot,
} from '../types';

export const deadlineApi = {
  getAll: async (skip = 0, limit = 100): Promise<Deadline[]> => {
    const response = await apiClient.get('/deadlines/', {
      params: { skip, limit },
    });
    return response.data;
  },

  getById: async (id: number): Promise<Deadline> => {
    const response = await apiClient.get(`/deadlines/${id}`);
    return response.data;
  },

  create: async (data: DeadlineCreate): Promise<Deadline> => {
    const response = await apiClient.post('/deadlines/', data);
    return response.data;
  },

  update: async (
    id: number,
    data: Partial<DeadlineCreate>
  ): Promise<Deadline> => {
    const response = await apiClient.put(`/deadlines/${id}`, data);
    return response.data;
  },

  updateStatus: async (
    id: number,
    status: string
  ): Promise<Deadline> => {
    const response = await apiClient.patch(`/deadlines/${id}/status`, {
      status,
    });
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/deadlines/${id}`);
  },

  getSnapshots: async (deadlineId: number): Promise<DeadlineSnapshot[]> => {
    const response = await apiClient.get(
      `/deadlines/${deadlineId}/snapshots`
    );
    return response.data;
  },
};
