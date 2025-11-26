import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { createJob, getJobs, getJob, deleteJob } from '@/services/api';
import type { CreateJobRequest } from '@/types/job.types';

export const useJobs = (page = 1, pageSize = 10) => {
  return useQuery({
    queryKey: ['jobs', page, pageSize],
    queryFn: () => getJobs(page, pageSize),
    refetchInterval: (data) => {
      // Auto-refresh every 5 seconds if any job is pending or running
      const hasActiveJobs = data?.jobs?.some(
        (job) => job.status === 'PENDING' || job.status === 'RUNNING'
      );
      return hasActiveJobs ? 5000 : false;
    },
    refetchOnWindowFocus: true, // Refetch when tab becomes active
  });
};

export const useJob = (jobId: string, enabled = true) => {
  return useQuery({
    queryKey: ['job', jobId],
    queryFn: () => getJob(jobId),
    enabled: enabled && !!jobId,
    refetchInterval: (data) => {
      // Auto-refresh every 2 seconds if job is pending or running
      if (data?.status === 'PENDING' || data?.status === 'RUNNING') {
        return 2000;
      }
      return false;
    },
    refetchOnWindowFocus: true, // Refetch when tab becomes active
  });
};

export const useCreateJob = () => {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (data: CreateJobRequest) => createJob(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['jobs'] });
    },
  });
};

export const useDeleteJob = () => {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (jobId: string) => deleteJob(jobId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['jobs'] });
    },
  });
};

