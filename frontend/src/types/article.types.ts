export interface ArticleSection {
  h2: string;
  content: string;
  h3_subsections?: Array<{
    h3: string;
    content: string;
  }>;
}

export interface FAQItem {
  question: string;
  answer: string;
}

export interface ArticleContent {
  h1: string;
  introduction: string;
  sections: ArticleSection[];
  conclusion?: string;
  faq?: FAQItem[];
}

export interface InternalLink {
  anchor_text: string;
  target_page: string;
  context?: string;
}

export interface ExternalReference {
  source: string;
  url: string;
  context: string;
}

export interface SEOMetadata {
  primary_keywords: string[];
  secondary_keywords: string[];
  keyword_density: number;
  word_count: number;
}

export interface Article {
  id: string;
  job_id: string;
  title: string;
  meta_description: string;
  content: ArticleContent;
  seo_metadata: SEOMetadata;
  internal_links: InternalLink[];
  external_references: ExternalReference[];
  word_count: number;
  created_at: string;
  updated_at: string;
}

export interface SERPResult {
  rank: number;
  url: string;
  title: string;
  snippet: string;
}

export interface SERPAnalysis {
  primary_keywords: string[];
  secondary_keywords: string[];
  common_themes: string[];
  serp_results: SERPResult[];
}

