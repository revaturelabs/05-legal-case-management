import axiosInstance from './axiosInstance';
import { CaseCreatePayload, CaseUpdatePayload, CaseListParams } from '../types/case.types';

export const casesApi = {
  create: async (payload: CaseCreatePayload) => {
    const response = await axiosInstance.post('/api/v1/cases', payload);
    return response.data;
  },

  list: async (params: CaseListParams) => {
    const response = await axiosInstance.get('/api/v1/cases', { params });
    return response.data;
  },

  getById: async (id: string) => {
    const response = await axiosInstance.get(`/api/v1/cases/${id}`);
    return response.data;
  },

  update: async (id: string, payload: CaseUpdatePayload) => {
    const response = await axiosInstance.put(`/api/v1/cases/${id}`, payload);
    return response.data;
  },
};
