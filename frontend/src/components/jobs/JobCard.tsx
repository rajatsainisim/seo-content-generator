import { Link } from 'react-router-dom';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import type { Job } from '@/types/job.types';
import { formatDate, getStatusColor, truncate } from '@/lib/utils';
import { Eye, Trash2 } from 'lucide-react';

interface JobCardProps {
  job: Job;
  onDelete?: (jobId: string) => void;
}

export function JobCard({ job, onDelete }: JobCardProps) {
  return (
    <Card>
      <CardHeader>
        <div className="flex items-start justify-between">
          <div className="space-y-1">
            <CardTitle className="text-lg">{truncate(job.topic, 60)}</CardTitle>
            <CardDescription>{formatDate(job.created_at)}</CardDescription>
          </div>
          <Badge className={getStatusColor(job.status)}>
            {job.status}
          </Badge>
        </div>
      </CardHeader>
      <CardContent>
        <div className="space-y-3">
          <div className="grid grid-cols-2 gap-2 text-sm">
            <div>
              <span className="text-gray-500">Word Count:</span>{' '}
              <span className="font-medium">{job.target_word_count}</span>
            </div>
            <div>
              <span className="text-gray-500">Language:</span>{' '}
              <span className="font-medium">{job.language.toUpperCase()}</span>
            </div>
          </div>

          {job.quality_score && (
            <div className="text-sm">
              <span className="text-gray-500">Quality Score:</span>{' '}
              <span className="font-medium text-primary">{job.quality_score}/100</span>
            </div>
          )}

          <div className="flex items-center space-x-2 pt-2">
            <Link to={`/jobs/${job.id}`} className="flex-1">
              <Button variant="default" size="sm" className="w-full">
                <Eye className="h-4 w-4 mr-2" />
                View Details
              </Button>
            </Link>
            {onDelete && (
              <Button
                variant="destructive"
                size="sm"
                onClick={() => onDelete(job.id)}
              >
                <Trash2 className="h-4 w-4" />
              </Button>
            )}
          </div>
        </div>
      </CardContent>
    </Card>
  );
}

