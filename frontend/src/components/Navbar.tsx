import { Link, useNavigate } from 'react-router-dom';
import { authService } from '../services/auth';

export default function Navbar() {
  const navigate = useNavigate();
  const user = authService.getCurrentUser();
  const isAnonymous = authService.isAnonymous();

  const handleLogout = () => {
    authService.logout();
    navigate('/login');
  };

  return (
    <nav className="bg-gradient-to-r from-primary-600 to-secondary-600 text-white shadow-lg">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex items-center">
            <Link to="/" className="flex items-center space-x-2">
              <span className="text-2xl font-bold">AI News Analyzer</span>
            </Link>
            <div className="hidden md:flex ml-10 space-x-4">
              <Link to="/" className="px-3 py-2 rounded-md text-sm font-medium hover:bg-primary-700">
                Analyze
              </Link>
              {user && !isAnonymous && (
                <Link to="/history" className="px-3 py-2 rounded-md text-sm font-medium hover:bg-primary-700">
                  History
                </Link>
              )}
            </div>
          </div>
          <div className="flex items-center space-x-4">
            {user ? (
              <>
                <span className="text-sm">
                  {isAnonymous ? 'Anonymous User' : user.email}
                </span>
                <button
                  onClick={handleLogout}
                  className="bg-white text-primary-600 px-4 py-2 rounded-md text-sm font-medium hover:bg-gray-100"
                >
                  Logout
                </button>
              </>
            ) : (
              <>
                <Link
                  to="/login"
                  className="px-4 py-2 rounded-md text-sm font-medium hover:bg-primary-700"
                >
                  Login
                </Link>
                <Link
                  to="/signup"
                  className="bg-white text-primary-600 px-4 py-2 rounded-md text-sm font-medium hover:bg-gray-100"
                >
                  Sign Up
                </Link>
              </>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
}
