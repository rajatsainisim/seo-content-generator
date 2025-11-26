import { useNavigate } from 'react-router-dom';
import { useCreateJob } from '@/hooks/useJobs';
import { JobForm } from '@/components/jobs/JobForm';
import type { CreateJobRequest } from '@/types/job.types';
import { ArrowLeft } from 'lucide-react';
import { Button } from '@/components/ui/button';

export function CreateJob() {
  const navigate = useNavigate();
  const createJob = useCreateJob();

  const handleSubmit = async (data: CreateJobRequest) => {
    try {
      const job = await createJob.mutateAsync(data);
      navigate(`/jobs/${job.id}`);
    } catch (error) {
      console.error('Failed to create job:', error);
      alert('Failed to create job. Please try again.');
    }
  };

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <div>
        <Button
          variant="ghost"
          onClick={() => navigate('/')}
          className="mb-4"
        >
          <ArrowLeft className="h-4 w-4 mr-2" />
          Back to Dashboard
        </Button>
        <h1 className="text-3xl font-bold">Create New Job</h1>
        <p className="text-gray-600 mt-1">
          Generate SEO-optimized articles powered by AI
        </p>
      </div>

      <JobForm onSubmit={handleSubmit} isSubmitting={createJob.isPending} />
    </div>
  );
}

