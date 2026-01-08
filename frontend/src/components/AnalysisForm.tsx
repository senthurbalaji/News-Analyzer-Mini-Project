import { useState } from 'react';
import { analysisAPI } from '../services/api';
import type { AnalysisResult } from '../types';

interface AnalysisFormProps {
  onResult: (result: AnalysisResult) => void;
}

export default function AnalysisForm({ onResult }: AnalysisFormProps) {
  const [inputType, setInputType] = useState<'text' | 'url' | 'file'>('text');
  const [text, setText] = useState('');
  const [url, setUrl] = useState('');
  const [title, setTitle] = useState('');
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      let result: AnalysisResult;

      if (inputType === 'file' && file) {
        result = await analysisAPI.analyzeFile(file, title || undefined);
      } else if (inputType === 'url' && url) {
        result = await analysisAPI.analyzeText('', title || undefined, url);
      } else if (inputType === 'text' && text) {
        result = await analysisAPI.analyzeText(text, title || undefined);
      } else {
        throw new Error('Please provide valid input');
      }

      onResult(result);
      setText('');
      setUrl('');
      setTitle('');
      setFile(null);
    } catch (err: any) {
      setError(err.response?.data?.detail || err.message || 'Failed to analyze content');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-lg p-6">
      <h2 className="text-2xl font-bold mb-4 text-gray-800">Analyze Content</h2>

      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-700 mb-2">Input Type</label>
        <div className="flex space-x-4">
          <button
            type="button"
            onClick={() => setInputType('text')}
            className={`px-4 py-2 rounded-md ${
              inputType === 'text'
                ? 'bg-primary-600 text-white'
                : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
          >
            Text
          </button>
          <button
            type="button"
            onClick={() => setInputType('url')}
            className={`px-4 py-2 rounded-md ${
              inputType === 'url'
                ? 'bg-primary-600 text-white'
                : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
          >
            URL
          </button>
          <button
            type="button"
            onClick={() => setInputType('file')}
            className={`px-4 py-2 rounded-md ${
              inputType === 'file'
                ? 'bg-primary-600 text-white'
                : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
          >
            File Upload
          </button>
        </div>
      </div>

      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label htmlFor="title" className="block text-sm font-medium text-gray-700 mb-1">
            Title (Optional)
          </label>
          <input
            type="text"
            id="title"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            placeholder="Article title..."
          />
        </div>

        {inputType === 'text' && (
          <div>
            <label htmlFor="text" className="block text-sm font-medium text-gray-700 mb-1">
              Text Content *
            </label>
            <textarea
              id="text"
              value={text}
              onChange={(e) => setText(e.target.value)}
              rows={8}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              placeholder="Paste the article text here..."
              required
            />
          </div>
        )}

        {inputType === 'url' && (
          <div>
            <label htmlFor="url" className="block text-sm font-medium text-gray-700 mb-1">
              Article URL *
            </label>
            <input
              type="url"
              id="url"
              value={url}
              onChange={(e) => setUrl(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              placeholder="https://example.com/article"
              required
            />
          </div>
        )}

        {inputType === 'file' && (
          <div>
            <label htmlFor="file" className="block text-sm font-medium text-gray-700 mb-1">
              Upload File (.txt) *
            </label>
            <input
              type="file"
              id="file"
              accept=".txt"
              onChange={(e) => setFile(e.target.files?.[0] || null)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              required
            />
          </div>
        )}

        {error && (
          <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-md">
            {error}
          </div>
        )}

        <button
          type="submit"
          disabled={loading}
          className="w-full bg-gradient-to-r from-primary-600 to-secondary-600 text-white py-3 px-4 rounded-md font-semibold hover:from-primary-700 hover:to-secondary-700 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {loading ? 'Analyzing...' : 'Analyze Content'}
        </button>
      </form>
    </div>
  );
}
