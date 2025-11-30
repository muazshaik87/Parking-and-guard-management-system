import { Shield, Activity, AlertTriangle } from 'lucide-react';
import { GuardActivity } from '../types';

interface GuardMonitoringProps {
  activities: GuardActivity[];
}

export function GuardMonitoring({ activities }: GuardMonitoringProps) {
  const formatDateTime = (timestamp: string) => {
    // Ensure timestamp is treated as UTC if it doesn't have timezone info
    let date: Date;
    if (timestamp.endsWith('Z') || timestamp.includes('+') || timestamp.includes('-', 10)) {
      date = new Date(timestamp);
    } else {
      date = new Date(timestamp + (timestamp.includes('T') ? 'Z' : ''));
    }
    
    return date.toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'active':
        return 'bg-green-100 text-green-700';
      case 'inactive':
        return 'bg-red-100 text-red-700';
      case 'alert':
        return 'bg-amber-100 text-amber-700';
      default:
        return 'bg-gray-100 text-gray-700';
    }
  };

  const getActivityIcon = (activityType: string) => {
    switch (activityType) {
      case 'check_in':
        return <Shield className="w-4 h-4" />;
      case 'acknowledgment':
        return <Activity className="w-4 h-4" />;
      case 'alert':
        return <AlertTriangle className="w-4 h-4" />;
      default:
        return <Activity className="w-4 h-4" />;
    }
  };

  const uniqueGuards = [...new Set(activities.map(a => a.guard_name))];

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100">
      <div className="p-6 border-b border-gray-100">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 bg-green-100 rounded-lg flex items-center justify-center">
            <Shield className="w-5 h-5 text-green-600" />
          </div>
          <div>
            <h2 className="text-lg font-semibold text-gray-900">Guard Monitoring</h2>
            <p className="text-sm text-gray-500">{uniqueGuards.length} guard{uniqueGuards.length !== 1 ? 's' : ''} monitored</p>
          </div>
        </div>
      </div>

      <div className="p-6">
        {activities.length === 0 ? (
          <div className="text-center py-12">
            <div className="w-16 h-16 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-4">
              <Shield className="w-8 h-8 text-gray-400" />
            </div>
            <p className="text-gray-500 text-sm">No guard activity recorded</p>
          </div>
        ) : (
          <div className="space-y-3">
            {activities.slice(0, 10).map((activity) => (
              <div
                key={activity.id}
                className="flex items-start gap-4 p-4 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors"
              >
                <div className={`w-10 h-10 rounded-lg flex items-center justify-center ${getStatusColor(activity.status)}`}>
                  {getActivityIcon(activity.activity_type)}
                </div>
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2 mb-1">
                    <p className="font-semibold text-gray-900">{activity.guard_name}</p>
                    <span className={`px-2 py-0.5 text-xs font-medium rounded-full ${getStatusColor(activity.status)}`}>
                      {activity.status}
                    </span>
                  </div>
                  <p className="text-sm text-gray-600 mb-1">
                    {activity.activity_type.replace('_', ' ')}
                    {activity.location && ` at ${activity.location}`}
                  </p>
                  <p className="text-xs text-gray-500">{formatDateTime(activity.timestamp)}</p>
                  {activity.notes && (
                    <p className="text-xs text-gray-600 mt-2 italic">{activity.notes}</p>
                  )}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
