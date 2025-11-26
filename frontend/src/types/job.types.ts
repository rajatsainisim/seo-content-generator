export type JobStatus = 'PENDING' | 'RUNNING' | 'COMPLETED' | 'FAILED';

export interface CreateJobRequest {
  topic: string;
  target_word_count?: number;
  language?: string;
}

export interface Job {
  id: string;
  topic: string;
  target_word_count: number;
  language: string;
  status: JobStatus;
  progress: number;
  current_step: string | null;
  quality_score: number | null;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  completed_at: string | null;
}

export interface JobListResponse {
  jobs: Job[];
  total: number;
  page: number;
  page_size: number;
}

