import apiClient from './apiClient';
import { ArchiveDirectory } from '../types';

export const archiveDirectoryApi = {
  getAll: async (skip = 0, limit = 100): Promise<ArchiveDirectory[]> => {
    const response = await apiClient.get('/archive-directories/', {
      params: { skip, limit },
    });
    return response.data;
  },

  getById: async (id: number): Promise<ArchiveDirectory> => {
    const response = await apiClient.get(`/archive-directories/${id}`);
    return response.data;
  },

  create: async (
    data: Partial<ArchiveDirectory>
  ): Promise<ArchiveDirectory> => {
    const response = await apiClient.post('/archive-directories/', data);
    return response.data;
  },

  update: async (
    id: number,
    data: Partial<ArchiveDirectory>
  ): Promise<ArchiveDirectory> => {
    const response = await apiClient.put(`/archive-directories/${id}`, data);
    return response.data;
  },

  updateStatus: async (
    id: number,
    status: string
  ): Promise<ArchiveDirectory> => {
    const response = await apiClient.patch(
      `/archive-directories/${id}/status`,
      { status }
    );
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/archive-directories/${id}`);
  },
};
