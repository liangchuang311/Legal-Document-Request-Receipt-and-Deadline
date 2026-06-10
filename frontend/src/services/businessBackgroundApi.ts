import apiClient from './apiClient';
import { BusinessBackground } from '../types';

export const businessBackgroundApi = {
  getAll: async (skip = 0, limit = 100): Promise<BusinessBackground[]> => {
    const response = await apiClient.get('/business-backgrounds/', {
      params: { skip, limit },
    });
    return response.data;
  },

  getById: async (id: number): Promise<BusinessBackground> => {
    const response = await apiClient.get(`/business-backgrounds/${id}`);
    return response.data;
  },

  create: async (
    data: Partial<BusinessBackground>
  ): Promise<BusinessBackground> => {
    const response = await apiClient.post('/business-backgrounds/', data);
    return response.data;
  },

  update: async (
    id: number,
    data: Partial<BusinessBackground>
  ): Promise<BusinessBackground> => {
    const response = await apiClient.put(`/business-backgrounds/${id}`, data);
    return response.data;
  },

  updateStatus: async (
    id: number,
    status: string
  ): Promise<BusinessBackground> => {
    const response = await apiClient.patch(
      `/business-backgrounds/${id}/status`,
      { status }
    );
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/business-backgrounds/${id}`);
  },
};
