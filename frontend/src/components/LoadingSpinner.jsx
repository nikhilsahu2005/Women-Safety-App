import React from 'react';
import { Loader2 } from 'lucide-react';

const LoadingSpinner = ({ fullScreen = false, size = 24 }) => {
  const content = <Loader2 className="animate-spin text-navy-900" size={size} />;
  if (fullScreen) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-slate-50">
        {content}
      </div>
    );
  }
  return <div className="flex items-center justify-center p-6">{content}</div>;
};

export default LoadingSpinner;