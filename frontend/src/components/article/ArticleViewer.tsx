import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import type { Article } from '@/types/article.types';
import { SEOMetadata } from './SEOMetadata';
import { KeywordAnalysis } from './KeywordAnalysis';
import { LinkingSuggestions } from './LinkingSuggestions';

interface ArticleViewerProps {
  article: Article;
}

export function ArticleViewer({ article }: ArticleViewerProps) {
  return (
    <Tabs defaultValue="preview" className="space-y-4">
      <TabsList className="grid w-full grid-cols-5">
        <TabsTrigger value="preview">Preview</TabsTrigger>
        <TabsTrigger value="seo">SEO Analysis</TabsTrigger>
        <TabsTrigger value="links">Links</TabsTrigger>
        <TabsTrigger value="faq">FAQ</TabsTrigger>
        <TabsTrigger value="raw">Raw JSON</TabsTrigger>
      </TabsList>

      <TabsContent value="preview">
        <Card>
          <CardHeader>
            <CardTitle className="text-2xl">{article.title}</CardTitle>
            <p className="text-gray-600 italic">{article.meta_description}</p>
          </CardHeader>
          <CardContent className="prose max-w-none">
            <h1 className="text-3xl font-bold mb-4">{article.content.h1}</h1>
            
            <div className="text-gray-700 mb-6">
              {article.content.introduction}
            </div>

            {article.content.sections.map((section, idx) => (
              <div key={idx} className="mb-8">
                <h2 className="text-2xl font-bold mb-3">{section.h2}</h2>
                <p className="text-gray-700 mb-4">{section.content}</p>
                
                {section.h3_subsections?.map((subsection, subIdx) => (
                  <div key={subIdx} className="ml-4 mb-4">
                    <h3 className="text-xl font-semibold mb-2">{subsection.h3}</h3>
                    <p className="text-gray-700">{subsection.content}</p>
                  </div>
                ))}
              </div>
            ))}

            {article.content.conclusion && (
              <div className="mb-6">
                <h2 className="text-2xl font-bold mb-3">Conclusion</h2>
                <p className="text-gray-700">{article.content.conclusion}</p>
              </div>
            )}
          </CardContent>
        </Card>
      </TabsContent>

      <TabsContent value="seo">
        <div className="space-y-4">
          <SEOMetadata metadata={article.seo_metadata} />
          <KeywordAnalysis metadata={article.seo_metadata} />
        </div>
      </TabsContent>

      <TabsContent value="links">
        <LinkingSuggestions
          internalLinks={article.internal_links}
          externalReferences={article.external_references}
        />
      </TabsContent>

      <TabsContent value="faq">
        <Card>
          <CardHeader>
            <CardTitle>Frequently Asked Questions</CardTitle>
          </CardHeader>
          <CardContent>
            {article.content.faq && article.content.faq.length > 0 ? (
              <div className="space-y-4">
                {article.content.faq.map((item, idx) => (
                  <div key={idx} className="border-b pb-4 last:border-0">
                    <h3 className="font-semibold text-lg mb-2">{item.question}</h3>
                    <p className="text-gray-700">{item.answer}</p>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-gray-500">No FAQ items generated</p>
            )}
          </CardContent>
        </Card>
      </TabsContent>

      <TabsContent value="raw">
        <Card>
          <CardContent className="pt-6">
            <pre className="bg-gray-100 p-4 rounded-lg overflow-auto max-h-[600px]">
              <code>{JSON.stringify(article, null, 2)}</code>
            </pre>
          </CardContent>
        </Card>
      </TabsContent>
    </Tabs>
  );
}

