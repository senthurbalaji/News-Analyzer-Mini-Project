import type { AnalysisResult } from '../types';

interface ResultCardProps {
  result: AnalysisResult;
}

export default function ResultCard({ result }: ResultCardProps) {
  const isFake = result.label === 'fake';
  const confidence = result.confidence_score;

  return (
    <div className="bg-white rounded-lg shadow-xl p-6 space-y-6">
      <div className="text-center">
        <div
          className={`inline-flex items-center justify-center w-32 h-32 rounded-full mb-4 ${
            isFake ? 'bg-red-100' : 'bg-green-100'
          }`}
        >
          <span className={`text-5xl font-bold ${isFake ? 'text-red-600' : 'text-green-600'}`}>
            {confidence.toFixed(0)}%
          </span>
        </div>
        <h2 className="text-3xl font-bold mb-2">
          {isFake ? (
            <span className="text-red-600">Likely FAKE News</span>
          ) : (
            <span className="text-green-600">Likely REAL News</span>
          )}
        </h2>
        <p className="text-gray-600">Confidence Score: {confidence.toFixed(2)}%</p>
      </div>

      <div className="border-t pt-4">
        <h3 className="text-xl font-semibold mb-2 text-gray-800">Summary</h3>
        <p className="text-gray-700">{result.summary}</p>
      </div>

      <div className="border-t pt-4">
        <h3 className="text-xl font-semibold mb-2 text-gray-800">Explanation</h3>
        <p className="text-gray-700">{result.explanation}</p>
      </div>

      {result.entities && result.entities.length > 0 && (
        <div className="border-t pt-4">
          <h3 className="text-xl font-semibold mb-2 text-gray-800">Named Entities</h3>
          <div className="flex flex-wrap gap-2">
            {result.entities.slice(0, 10).map((entity, index) => (
              <span
                key={index}
                className="inline-block bg-primary-100 text-primary-800 px-3 py-1 rounded-full text-sm"
              >
                {entity.word} <span className="text-xs text-primary-600">({entity.type})</span>
              </span>
            ))}
          </div>
        </div>
      )}

      <div className="border-t pt-4">
        <h3 className="text-xl font-semibold mb-2 text-gray-800">Sentiment</h3>
        <span className="inline-block bg-secondary-100 text-secondary-800 px-4 py-2 rounded-full capitalize">
          {result.sentiment}
        </span>
      </div>

      {result.source_info && (
        <div className="border-t pt-4">
          <h3 className="text-xl font-semibold mb-2 text-gray-800">Source Credibility</h3>
          <div
            className={`p-3 rounded-md ${
              result.source_info.status === 'credible'
                ? 'bg-green-50 text-green-800'
                : result.source_info.status === 'suspicious'
                ? 'bg-red-50 text-red-800'
                : 'bg-gray-50 text-gray-800'
            }`}
          >
            <p className="font-semibold capitalize">Status: {result.source_info.status}</p>
            <p className="text-sm mt-1">{result.source_info.notes}</p>
          </div>
        </div>
      )}

      <div className="border-t pt-4 text-center">
        <p className="text-sm text-gray-500 italic">
          ⚠️ Disclaimer: AI predictions are advisory only. Always verify information before taking
          action.
        </p>
      </div>
    </div>
  );
}
