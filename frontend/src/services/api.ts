import axios from 'axios';
import type { CreateJobRequest, Job, JobListResponse } from '@/types/job.types';
import type { Article } from '@/types/article.types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Health Check
export const healthCheck = async () => {
  const response = await api.get('/health');
  return response.data;
};

// Job APIs
export const createJob = async (data: CreateJobRequest): Promise<Job> => {
  const response = await api.post('/jobs', data);
  return response.data;
};

export const getJobs = async (page = 1, pageSize = 10): Promise<JobListResponse> => {
  const response = await api.get('/jobs', {
    params: { page, page_size: pageSize },
  });
  return response.data;
};

export const getJob = async (jobId: string): Promise<Job> => {
  const response = await api.get(`/jobs/${jobId}`);
  return response.data;
};

export const deleteJob = async (jobId: string): Promise<void> => {
  await api.delete(`/jobs/${jobId}`);
};

// Article APIs
export const getArticle = async (jobId: string): Promise<Article> => {
  const response = await api.get(`/jobs/${jobId}/article`);
  return response.data;
};

export const validateArticle = async (jobId: string) => {
  const response = await api.post(`/jobs/${jobId}/validate`);
  return response.data;
};

export const exportArticle = async (jobId: string, format: 'json' | 'markdown' = 'json') => {
  const response = await api.get(`/jobs/${jobId}/export`, {
    params: { format },
    responseType: format === 'json' ? 'json' : 'blob',
  });
  return response.data;
};

export default api;

