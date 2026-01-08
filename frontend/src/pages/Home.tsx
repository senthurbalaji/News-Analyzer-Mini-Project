import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import AnalysisForm from '../components/AnalysisForm';
import ResultCard from '../components/ResultCard';
import type { AnalysisResult } from '../types';

export default function Home() {
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const navigate = useNavigate();

  const handleResult = (analysisResult: AnalysisResult) => {
    setResult(analysisResult);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  return (
    <div className="min-h-screen bg-gradient-to-b from-gray-50 to-gray-100">
      <div className="max-w-4xl mx-auto py-8 px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            AI-Powered Fake News Detection
          </h1>
          <p className="text-xl text-gray-600">
            Analyze articles, detect misinformation, and get credibility insights
          </p>
        </div>

        {result && (
          <div className="mb-8">
            <ResultCard result={result} />
            <div className="mt-4 text-center">
              <button
                onClick={() => setResult(null)}
                className="text-primary-600 hover:text-primary-700 font-medium"
              >
                ← Analyze Another Article
              </button>
            </div>
          </div>
        )}

        {!result && <AnalysisForm onResult={handleResult} />}
      </div>
    </div>
  );
}
