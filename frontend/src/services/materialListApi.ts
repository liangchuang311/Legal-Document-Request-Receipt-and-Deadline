import apiClient from './apiClient';
import { MaterialList } from '../types';

export const materialListApi = {
  getAll: async (skip = 0, limit = 100): Promise<MaterialList[]> => {
    const response = await apiClient.get('/material-lists/', {
      params: { skip, limit },
    });
    return response.data;
  },

  getById: async (id: number): Promise<MaterialList> => {
    const response = await apiClient.get(`/material-lists/${id}`);
    return response.data;
  },

  create: async (data: Partial<MaterialList>): Promise<MaterialList> => {
    const response = await apiClient.post('/material-lists/', data);
    return response.data;
  },

  update: async (
    id: number,
    data: Partial<MaterialList>
  ): Promise<MaterialList> => {
    const response = await apiClient.put(`/material-lists/${id}`, data);
    return response.data;
  },

  updateStatus: async (
    id: number,
    status: string
  ): Promise<MaterialList> => {
    const response = await apiClient.patch(`/material-lists/${id}/status`, {
      status,
    });
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/material-lists/${id}`);
  },
};
