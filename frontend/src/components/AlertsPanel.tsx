import { AlertTriangle, X, CheckCircle } from 'lucide-react';
import { SystemAlert } from '../types';
import { api } from '../api';

interface AlertsPanelProps {
  alerts: SystemAlert[];
  onAlertsChange: () => void;
}

export function AlertsPanel({ alerts, onAlertsChange }: AlertsPanelProps) {
  const getSeverityColor = (severity: string) => {
    switch (severity) {
      case 'critical':
        return 'bg-red-100 text-red-700 border-red-200';
      case 'high':
        return 'bg-orange-100 text-orange-700 border-orange-200';
      case 'medium':
        return 'bg-amber-100 text-amber-700 border-amber-200';
      case 'low':
        return 'bg-yellow-100 text-yellow-700 border-yellow-200';
      default:
        return 'bg-gray-100 text-gray-700 border-gray-200';
    }
  };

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

  const handleResolveAlert = async (alertId: string) => {
    try {
      await api.resolveAlert(alertId, 'system_admin');
      onAlertsChange();
    } catch (error) {
      console.error('Failed to resolve alert:', error);
    }
  };

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100">
      <div className="p-6 border-b border-gray-100">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 bg-amber-100 rounded-lg flex items-center justify-center">
            <AlertTriangle className="w-5 h-5 text-amber-600" />
          </div>
          <div>
            <h2 className="text-lg font-semibold text-gray-900">Active Alerts</h2>
            <p className="text-sm text-gray-500">{alerts.length} alert{alerts.length !== 1 ? 's' : ''} requiring attention</p>
          </div>
        </div>
      </div>

      <div className="p-6">
        {alerts.length === 0 ? (
          <div className="text-center py-12">
            <div className="w-16 h-16 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-4">
              <CheckCircle className="w-8 h-8 text-green-600" />
            </div>
            <p className="text-gray-900 font-medium mb-1">All Clear</p>
            <p className="text-gray-500 text-sm">No active alerts at this time</p>
          </div>
        ) : (
          <div className="space-y-3">
            {alerts.map((alert) => (
              <div
                key={alert.id}
                className={`p-4 rounded-lg border ${getSeverityColor(alert.severity)}`}
              >
                <div className="flex items-start justify-between gap-4">
                  <div className="flex-1">
                    <div className="flex items-center gap-2 mb-2">
                      <AlertTriangle className="w-4 h-4" />
                      <span className="text-xs font-semibold uppercase tracking-wider">
                        {alert.severity} - {alert.alert_type.replace('_', ' ')}
                      </span>
                    </div>
                    <p className="font-medium mb-2">{alert.message}</p>
                    <p className="text-xs opacity-75">{formatDateTime(alert.created_at)}</p>
                  </div>
                  <button
                    onClick={() => handleResolveAlert(alert.id)}
                    className="flex items-center gap-1 px-3 py-1.5 bg-white bg-opacity-50 hover:bg-opacity-75 rounded-lg text-xs font-medium transition-colors"
                  >
                    <X className="w-3 h-3" />
                    Resolve
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
