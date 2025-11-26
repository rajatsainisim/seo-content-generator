# Frontend - SEO Content Generator UI

Modern React application with TypeScript, Vite, and Shadcn/ui for managing SEO content generation jobs.

## 🚀 Quick Start

### Using Docker (Recommended)

```bash
# From project root
docker-compose up -d frontend

# View logs
docker-compose logs -f frontend
```

### Local Development

```bash
cd frontend

# Install dependencies
npm install

# Set environment variables
echo "VITE_API_BASE_URL=http://localhost:8000/api/v1" > .env

# Start development server
npm run dev
```

Access at: http://localhost:3000

## 📁 Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── ui/              # Shadcn UI components
│   │   │   ├── button.tsx
│   │   │   ├── card.tsx
│   │   │   ├── input.tsx
│   │   │   ├── badge.tsx
│   │   │   ├── progress.tsx
│   │   │   ├── label.tsx
│   │   │   └── tabs.tsx
│   │   ├── layout/          # Layout components
│   │   │   ├── Header.tsx
│   │   │   └── Layout.tsx
│   │   ├── jobs/            # Job-related components
│   │   │   ├── JobForm.tsx
│   │   │   ├── JobList.tsx
│   │   │   ├── JobCard.tsx
│   │   │   └── JobStatus.tsx
│   │   └── article/         # Article viewer components
│   │       ├── ArticleViewer.tsx
│   │       ├── SEOMetadata.tsx
│   │       ├── KeywordAnalysis.tsx
│   │       └── LinkingSuggestions.tsx
│   ├── pages/               # Route pages
│   │   ├── Dashboard.tsx
│   │   ├── CreateJob.tsx
│   │   └── JobDetails.tsx
│   ├── hooks/               # Custom React hooks
│   │   ├── useJobs.ts
│   │   └── useArticle.ts
│   ├── services/            # API client
│   │   └── api.ts
│   ├── types/               # TypeScript types
│   │   ├── job.types.ts
│   │   └── article.types.ts
│   ├── lib/                 # Utilities
│   │   └── utils.ts
│   ├── styles/
│   │   └── globals.css
│   ├── App.tsx
│   └── main.tsx
├── public/
├── package.json
├── tsconfig.json
├── vite.config.ts
├── tailwind.config.js
└── Dockerfile
```

## 🎨 Features

### Pages

1. **Dashboard** (`/`)
   - List of all jobs
   - Job statistics
   - Quick actions

2. **Create Job** (`/create`)
   - Form to create new job
   - Field validation
   - Real-time feedback

3. **Job Details** (`/jobs/:id`)
   - Job status tracking
   - Progress indicator
   - Article viewer (when complete)

### Components

#### Job Components
- `JobForm` - Create new jobs
- `JobList` - Display jobs grid
- `JobCard` - Individual job card
- `JobStatus` - Status indicator with progress

#### Article Components
- `ArticleViewer` - Tabbed article display
- `SEOMetadata` - SEO metrics
- `KeywordAnalysis` - Keyword breakdown
- `LinkingSuggestions` - Link recommendations

## 🔧 Configuration

### Environment Variables

Create `.env`:

```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

### TailwindCSS

Configured with Shadcn/ui theme in `tailwind.config.js`.

### TypeScript

Strict mode enabled with path aliases:
```typescript
import { Button } from '@/components/ui/button'
```

## 🎯 Key Technologies

### React Query (TanStack Query)

Used for server state management:

```typescript
// Automatic refetching for running jobs
const { data: job } = useJob(jobId);

// Mutations with cache invalidation
const createJob = useCreateJob();
```

### React Hook Form + Zod

Form validation:

```typescript
const schema = z.object({
  topic: z.string().min(5).max(500),
  target_word_count: z.number().min(500).max(5000)
});
```

### React Router v6

Client-side routing:

```typescript
<Routes>
  <Route path="/" element={<Dashboard />} />
  <Route path="/create" element={<CreateJob />} />
  <Route path="/jobs/:id" element={<JobDetails />} />
</Routes>
```

## 🔌 API Integration

### API Client (`src/services/api.ts`)

```typescript
// Base configuration
const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
});

// Example usage
const job = await createJob({
  topic: "productivity tools",
  target_word_count: 1500
});
```

### Custom Hooks

#### useJobs
```typescript
const { data, isLoading } = useJobs(page, pageSize);
```

#### useJob
```typescript
const { data: job } = useJob(jobId);
// Auto-refreshes every 3s if job is pending/running
```

#### useArticle
```typescript
const { data: article } = useArticle(jobId, enabled);
```

## 🎨 Styling

### Shadcn/ui Components

Pre-built, accessible components:
- `<Button>` - Multiple variants
- `<Card>` - Content containers
- `<Badge>` - Status indicators
- `<Progress>` - Progress bars
- `<Tabs>` - Tabbed content

### Utility Classes

```typescript
import { cn } from '@/lib/utils'

<div className={cn("base-class", condition && "conditional-class")} />
```

## 🏗️ Build & Deploy

### Development

```bash
npm run dev    # Start dev server
npm run lint   # Run ESLint
npm run build  # Build for production
npm run preview # Preview production build
```

### Production Build

```bash
# Build optimized bundle
npm run build

# Output in dist/
# Serve with any static file server
```

### Docker Build

```bash
docker build -t seo-frontend .
docker run -p 3000:3000 seo-frontend
```

## 📦 Adding New Features

### 1. Add New Page

```typescript
// src/pages/NewPage.tsx
export function NewPage() {
  return <div>New Page</div>;
}

// Add route in App.tsx
<Route path="/new" element={<NewPage />} />
```

### 2. Add New Component

```typescript
// src/components/features/NewComponent.tsx
export function NewComponent() {
  return <div>Component</div>;
}
```

### 3. Add New API Endpoint

```typescript
// src/services/api.ts
export const newEndpoint = async () => {
  const response = await api.get('/new-endpoint');
  return response.data;
};

// Create hook in src/hooks/useNewFeature.ts
export const useNewFeature = () => {
  return useQuery({
    queryKey: ['new-feature'],
    queryFn: newEndpoint
  });
};
```

## 🧪 Testing

```bash
# Run tests (if configured)
npm run test

# Type checking
npm run tsc --noEmit
```

## 📱 Responsive Design

- Mobile-first approach
- Breakpoints:
  - `sm`: 640px
  - `md`: 768px
  - `lg`: 1024px
  - `xl`: 1280px
  - `2xl`: 1536px

## ⚡ Performance

- Code splitting with Vite
- Lazy loading routes
- React Query caching
- Optimized re-renders

## 🎯 Best Practices

1. **Component Organization**
   - Keep components small and focused
   - Use composition over inheritance
   - Extract reusable logic to hooks

2. **Type Safety**
   - Define interfaces for all data
   - Use strict TypeScript config
   - Avoid `any` types

3. **State Management**
   - Use React Query for server state
   - Use local state for UI state
   - Minimize global state

4. **Styling**
   - Use Tailwind utility classes
   - Create reusable variants
   - Follow Shadcn/ui patterns

## 🔍 Debugging

```bash
# View in browser console
console.log(import.meta.env)

# React DevTools
# Install browser extension

# Check API calls
# Network tab in DevTools
```

## 📚 Resources

- [React Documentation](https://react.dev/)
- [TypeScript Documentation](https://www.typescriptlang.org/)
- [Vite Documentation](https://vitejs.dev/)
- [TailwindCSS Documentation](https://tailwindcss.com/)
- [Shadcn/ui Documentation](https://ui.shadcn.com/)
- [TanStack Query Documentation](https://tanstack.com/query/)

---

**Built with React 18 + TypeScript + Vite**

