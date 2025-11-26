import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import type { SEOMetadata } from '@/types/article.types';
import { Key } from 'lucide-react';

interface KeywordAnalysisProps {
  metadata: SEOMetadata;
}

export function KeywordAnalysis({ metadata }: KeywordAnalysisProps) {
  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center">
          <Key className="h-5 w-5 mr-2" />
          Keyword Analysis
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <div>
          <h4 className="text-sm font-medium mb-2">Primary Keywords</h4>
          <div className="flex flex-wrap gap-2">
            {metadata.primary_keywords.map((keyword, idx) => (
              <Badge key={idx} variant="default">
                {keyword}
              </Badge>
            ))}
          </div>
        </div>
        <div>
          <h4 className="text-sm font-medium mb-2">Secondary Keywords</h4>
          <div className="flex flex-wrap gap-2">
            {metadata.secondary_keywords.map((keyword, idx) => (
              <Badge key={idx} variant="secondary">
                {keyword}
              </Badge>
            ))}
          </div>
        </div>
      </CardContent>
    </Card>
  );
}

