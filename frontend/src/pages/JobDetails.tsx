import { useParams, useNavigate } from 'react-router-dom';
import { useJob } from '@/hooks/useJobs';
import { useArticle } from '@/hooks/useArticle';
import { JobStatus } from '@/components/jobs/JobStatus';
import { ArticleViewer } from '@/components/article/ArticleViewer';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { ArrowLeft, Loader2, Download } from 'lucide-react';
import { formatDate } from '@/lib/utils';

export function JobDetails() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { data: job, isLoading: jobLoading } = useJob(id || '');
  const { data: article, isLoading: articleLoading, error: articleError } = useArticle(
    id || '',
    job?.status === 'COMPLETED'
  );

  // Debug logging
  console.log('Job Status:', job?.status);
  console.log('Article Data:', article);
  console.log('Article Loading:', articleLoading);
  console.log('Article Error:', articleError);

  if (jobLoading) {
    return (
      <div className="flex items-center justify-center py-12">
        <Loader2 className="h-8 w-8 animate-spin text-primary" />
      </div>
    );
  }

  if (!job) {
    return (
      <div className="bg-red-50 border border-red-200 rounded-lg p-4">
        <p className="text-red-800">Job not found</p>
      </div>
    );
  }

  const handleExport = () => {
    if (article) {
      const blob = new Blob([JSON.stringify(article, null, 2)], {
        type: 'application/json',
      });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `article-${job.id}.json`;
      a.click();
      URL.revokeObjectURL(url);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <Button variant="ghost" onClick={() => navigate('/')} className="mb-4">
          <ArrowLeft className="h-4 w-4 mr-2" />
          Back to Dashboard
        </Button>
        <div className="flex items-start justify-between">
          <div>
            <h1 className="text-3xl font-bold">{job.topic}</h1>
            <p className="text-gray-600 mt-1">Created {formatDate(job.created_at)}</p>
          </div>
          {article && (
            <Button onClick={handleExport}>
              <Download className="h-4 w-4 mr-2" />
              Export JSON
            </Button>
          )}
        </div>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Job Status</CardTitle>
        </CardHeader>
        <CardContent>
          <JobStatus job={job} />
        </CardContent>
      </Card>

      {job.status === 'COMPLETED' && article && !articleLoading && (
        <ArticleViewer article={article} />
      )}

      {job.status === 'COMPLETED' && articleLoading && (
        <div className="flex items-center justify-center py-12">
          <Loader2 className="h-8 w-8 animate-spin text-primary" />
        </div>
      )}
    </div>
  );
}

