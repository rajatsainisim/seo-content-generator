import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import type { CreateJobRequest } from '@/types/job.types';

const jobSchema = z.object({
  topic: z.string().min(5, 'Topic must be at least 5 characters').max(500),
  target_word_count: z.number().min(500).max(5000).optional(),
  language: z.string().length(2).optional(),
});

type JobFormData = z.infer<typeof jobSchema>;

interface JobFormProps {
  onSubmit: (data: CreateJobRequest) => void;
  isSubmitting?: boolean;
}

export function JobForm({ onSubmit, isSubmitting = false }: JobFormProps) {
  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm<JobFormData>({
    resolver: zodResolver(jobSchema),
    defaultValues: {
      target_word_count: 1500,
      language: 'en',
    },
  });

  return (
    <Card>
      <CardHeader>
        <CardTitle>Create New Article Job</CardTitle>
        <CardDescription>
          Enter a topic or keyword to generate an SEO-optimized article
        </CardDescription>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
          <div className="space-y-2">
            <Label htmlFor="topic">Topic / Primary Keyword *</Label>
            <Input
              id="topic"
              placeholder="e.g., best productivity tools for remote teams"
              {...register('topic')}
              disabled={isSubmitting}
            />
            {errors.topic && (
              <p className="text-sm text-red-600">{errors.topic.message}</p>
            )}
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div className="space-y-2">
              <Label htmlFor="target_word_count">Target Word Count</Label>
              <Input
                id="target_word_count"
                type="number"
                placeholder="1500"
                {...register('target_word_count', { valueAsNumber: true })}
                disabled={isSubmitting}
              />
              {errors.target_word_count && (
                <p className="text-sm text-red-600">{errors.target_word_count.message}</p>
              )}
            </div>

            <div className="space-y-2">
              <Label htmlFor="language">Language Code</Label>
              <Input
                id="language"
                placeholder="en"
                maxLength={2}
                {...register('language')}
                disabled={isSubmitting}
              />
              {errors.language && (
                <p className="text-sm text-red-600">{errors.language.message}</p>
              )}
            </div>
          </div>

          <Button type="submit" className="w-full" disabled={isSubmitting}>
            {isSubmitting ? 'Creating...' : 'Generate Article'}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}

