import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import type { SEOMetadata as SEOMetadataType } from '@/types/article.types';
import { BarChart3 } from 'lucide-react';

interface SEOMetadataProps {
  metadata: SEOMetadataType;
}

export function SEOMetadata({ metadata }: SEOMetadataProps) {
  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center">
          <BarChart3 className="h-5 w-5 mr-2" />
          SEO Metadata
        </CardTitle>
      </CardHeader>
      <CardContent>
        <div className="grid grid-cols-2 gap-4">
          <div className="space-y-1">
            <p className="text-sm text-gray-500">Word Count</p>
            <p className="text-2xl font-bold">{metadata.word_count}</p>
          </div>
          <div className="space-y-1">
            <p className="text-sm text-gray-500">Keyword Density</p>
            <p className="text-2xl font-bold">{(metadata.keyword_density * 100).toFixed(2)}%</p>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}

