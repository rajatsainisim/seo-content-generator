import { Badge } from '@/components/ui/badge';
import { Progress } from '@/components/ui/progress';
import type { Job } from '@/types/job.types';
import { getStatusColor } from '@/lib/utils';
import { Loader2, CheckCircle, XCircle, Clock } from 'lucide-react';
import { useEffect, useState } from 'react';

interface JobStatusProps {
  job: Job;
}

export function JobStatus({ job }: JobStatusProps) {
  const [displayProgress, setDisplayProgress] = useState(job.progress || 0);

  // Animate progress changes
  useEffect(() => {
    const targetProgress = job.progress || 0;
    
    if (displayProgress < targetProgress) {
      const timer = setInterval(() => {
        setDisplayProgress((prev) => {
          if (prev >= targetProgress) {
            clearInterval(timer);
            return targetProgress;
          }
          return Math.min(prev + 1, targetProgress);
        });
      }, 30); // Smooth animation over ~30ms per %
      
      return () => clearInterval(timer);
    } else {
      setDisplayProgress(targetProgress);
    }
  }, [job.progress]);

  const getStatusIcon = () => {
    switch (job.status) {
      case 'COMPLETED':
        return <CheckCircle className="h-4 w-4 text-green-600" />;
      case 'FAILED':
        return <XCircle className="h-4 w-4 text-red-600" />;
      case 'RUNNING':
        return <Loader2 className="h-4 w-4 text-blue-600 animate-spin" />;
      case 'PENDING':
        return <Clock className="h-4 w-4 text-yellow-600" />;
      default:
        return null;
    }
  };

  return (
    <div className="space-y-3">
      <div className="flex items-center justify-between">
        <div className="flex items-center space-x-2">
          {getStatusIcon()}
          <Badge className={getStatusColor(job.status)}>
            {job.status.toUpperCase()}
          </Badge>
        </div>
        {job.quality_score && (
          <div className="text-sm font-medium">
            Quality Score: <span className="text-primary">{job.quality_score}/100</span>
          </div>
        )}
      </div>

      {(job.status === 'RUNNING' || job.status === 'PENDING') && (
        <div className="space-y-1">
          <div className="flex items-center justify-between text-sm">
            <span className="text-gray-600">{job.current_step || 'Initializing...'}</span>
            <span className="font-mono text-gray-900">{Math.floor(displayProgress)}%</span>
          </div>
          <Progress value={displayProgress} />
        </div>
      )}

      {job.status === 'FAILED' && job.error_message && (
        <div className="bg-red-50 border border-red-200 rounded-md p-3">
          <p className="text-sm text-red-800">{job.error_message}</p>
        </div>
      )}
    </div>
  );
}

