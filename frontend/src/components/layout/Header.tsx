import { Link } from 'react-router-dom';
import { FileText } from 'lucide-react';

export function Header() {
  return (
    <header className="border-b bg-white">
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          <Link to="/" className="flex items-center space-x-2">
            <FileText className="h-6 w-6 text-primary" />
            <span className="text-xl font-bold">SEO Content Generator</span>
          </Link>
          <nav className="flex items-center space-x-6">
            <Link
              to="/"
              className="text-sm font-medium text-gray-700 hover:text-primary transition-colors"
            >
              Dashboard
            </Link>
            <Link
              to="/create"
              className="text-sm font-medium text-gray-700 hover:text-primary transition-colors"
            >
              Create Job
            </Link>
          </nav>
        </div>
      </div>
    </header>
  );
}

