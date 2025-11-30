import { History, ArrowRight } from 'lucide-react';
import { ParkingSession } from '../types';

interface ParkingHistoryProps {
  history: ParkingSession[];
}

export function ParkingHistory({ history }: ParkingHistoryProps) {
  const formatDateTime = (timestamp: string) => {
    // Ensure timestamp is treated as UTC if it doesn't have timezone info
    let date: Date;
    if (timestamp.endsWith('Z') || timestamp.includes('+') || timestamp.includes('-', 10)) {
      // Has timezone info, parse directly
      date = new Date(timestamp);
    } else {
      // No timezone info, assume UTC and append 'Z'
      date = new Date(timestamp + (timestamp.includes('T') ? 'Z' : ''));
    }
    
    return date.toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      hour12: true,
      timeZone: Intl.DateTimeFormat().resolvedOptions().timeZone
    });
  };

  const formatDuration = (seconds?: number, minutes?: number) => {
    // Use seconds if available, otherwise calculate from minutes
    let totalSeconds = seconds;
    if (totalSeconds === undefined || totalSeconds === null) {
      totalSeconds = (minutes || 0) * 60;
    }
    
    const hours = Math.floor(totalSeconds / 3600);
    const mins = Math.floor((totalSeconds % 3600) / 60);
    const secs = totalSeconds % 60;
    
    if (hours > 0) {
      return `${hours}h ${mins}m ${secs}s`;
    }
    if (mins > 0) {
      return `${mins}m ${secs}s`;
    }
    return `${secs}s`;
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'inside':
        return 'bg-green-100 text-green-700';
      case 'exited':
        return 'bg-gray-100 text-gray-700';
      default:
        return 'bg-yellow-100 text-yellow-700';
    }
  };

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100">
      <div className="p-6 border-b border-gray-100">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 bg-gray-100 rounded-lg flex items-center justify-center">
            <History className="w-5 h-5 text-gray-600" />
          </div>
          <div>
            <h2 className="text-lg font-semibold text-gray-900">Recent History</h2>
            <p className="text-sm text-gray-500">Last {history.length} parking sessions</p>
          </div>
        </div>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full">
          <thead className="bg-gray-50 border-b border-gray-100">
            <tr>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Plate Number
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Entry Time
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Exit Time
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Duration
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Status
              </th>
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-100">
            {history.length === 0 ? (
              <tr>
                <td colSpan={5} className="px-6 py-12 text-center text-sm text-gray-500">
                  No parking history available
                </td>
              </tr>
            ) : (
              history.map((session) => (
                <tr key={session.id} className="hover:bg-gray-50 transition-colors">
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className="font-semibold text-gray-900">{session.plate_number}</span>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-600">
                    {formatDateTime(session.entry_time)}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-600">
                    {session.exit_time ? formatDateTime(session.exit_time) : (
                      <span className="flex items-center gap-1 text-blue-600">
                        <ArrowRight className="w-4 h-4" />
                        Inside
                      </span>
                    )}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900 font-medium">
                    {session.duration_seconds !== undefined ? formatDuration(session.duration_seconds) : 
                     session.duration_minutes !== undefined ? formatDuration(undefined, session.duration_minutes) : '-'}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className={`px-2 py-1 text-xs font-medium rounded-full ${getStatusColor(session.status)}`}>
                      {session.status}
                    </span>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
