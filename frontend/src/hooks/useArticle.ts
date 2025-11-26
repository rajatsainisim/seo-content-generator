import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { getArticle, validateArticle, exportArticle } from '@/services/api';

export const useArticle = (jobId: string, enabled = true) => {
  return useQuery({
    queryKey: ['article', jobId],
    queryFn: () => getArticle(jobId),
    enabled: enabled && !!jobId,
  });
};

export const useValidateArticle = () => {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (jobId: string) => validateArticle(jobId),
    onSuccess: (_, jobId) => {
      queryClient.invalidateQueries({ queryKey: ['article', jobId] });
    },
  });
};

export const useExportArticle = () => {
  return useMutation({
    mutationFn: ({ jobId, format }: { jobId: string; format: 'json' | 'markdown' }) =>
      exportArticle(jobId, format),
  });
};

