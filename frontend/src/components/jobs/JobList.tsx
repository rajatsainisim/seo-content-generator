import { JobCard } from './JobCard';
import type { Job } from '@/types/job.types';

interface JobListProps {
  jobs: Job[];
  onDelete?: (jobId: string) => void;
}

export function JobList({ jobs, onDelete }: JobListProps) {
  if (jobs.length === 0) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-500">No jobs found. Create your first article!</p>
      </div>
    );
  }

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      {jobs.map((job) => (
        <JobCard key={job.id} job={job} onDelete={onDelete} />
      ))}
    </div>
  );
}

