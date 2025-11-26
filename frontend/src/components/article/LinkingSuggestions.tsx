import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import type { InternalLink, ExternalReference } from '@/types/article.types';
import { Link as LinkIcon, ExternalLink } from 'lucide-react';

interface LinkingSuggestionsProps {
  internalLinks: InternalLink[];
  externalReferences: ExternalReference[];
}

export function LinkingSuggestions({ internalLinks, externalReferences }: LinkingSuggestionsProps) {
  return (
    <div className="space-y-4">
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center">
            <LinkIcon className="h-5 w-5 mr-2" />
            Internal Links ({internalLinks.length})
          </CardTitle>
        </CardHeader>
        <CardContent>
          {internalLinks.length > 0 ? (
            <div className="space-y-3">
              {internalLinks.map((link, idx) => (
                <div key={idx} className="border-b pb-3 last:border-0">
                  <p className="font-medium">{link.anchor_text}</p>
                  <p className="text-sm text-gray-600">→ {link.target_page}</p>
                  {link.context && (
                    <p className="text-sm text-gray-500 mt-1">{link.context}</p>
                  )}
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500">No internal links suggested</p>
          )}
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle className="flex items-center">
            <ExternalLink className="h-5 w-5 mr-2" />
            External References ({externalReferences.length})
          </CardTitle>
        </CardHeader>
        <CardContent>
          {externalReferences.length > 0 ? (
            <div className="space-y-3">
              {externalReferences.map((ref, idx) => (
                <div key={idx} className="border-b pb-3 last:border-0">
                  <p className="font-medium">{ref.source}</p>
                  <a
                    href={ref.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-sm text-blue-600 hover:underline break-all"
                  >
                    {ref.url}
                  </a>
                  <p className="text-sm text-gray-500 mt-1">{ref.context}</p>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500">No external references suggested</p>
          )}
        </CardContent>
      </Card>
    </div>
  );
}

