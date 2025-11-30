import { ParkingSession, GuardActivity, SystemAlert, Statistics, Detection } from './types';

const API_BASE_URL = 'http://localhost:8000/api';

// Timeout for API calls (10 seconds)
const API_TIMEOUT = 10000;

// Fetch with timeout
async function fetchWithTimeout(url: string, options: RequestInit = {}, timeout = API_TIMEOUT): Promise<Response> {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeout);
  
  try {
    const response = await fetch(url, {
      ...options,
      signal: controller.signal
    });
    clearTimeout(timeoutId);
    return response;
  } catch (error: unknown) {
    clearTimeout(timeoutId);
    if (error instanceof Error && error.name === 'AbortError') {
      throw new Error('Request timeout - server is taking too long to respond');
    }
    throw error;
  }
}

export const api = {
  async getCurrentVehicles(): Promise<ParkingSession[]> {
    try {
      const response = await fetchWithTimeout(`${API_BASE_URL}/parking/current`);
      if (!response.ok) return [];
      const data = await response.json().catch(() => ({}));
      return Array.isArray(data?.vehicles) ? data.vehicles : [];
    } catch {
      return [];
    }
  },

  async getParkingHistory(plateNumber?: string, limit: number = 100): Promise<ParkingSession[]> {
    const url = new URL(`${API_BASE_URL}/parking/history`);
    if (plateNumber) url.searchParams.append('plate_number', plateNumber);
    url.searchParams.append('limit', limit.toString());

    try {
      const response = await fetchWithTimeout(url.toString());
      if (!response.ok) return [];
      const data = await response.json().catch(() => ({}));
      return Array.isArray(data?.history) ? data.history : [];
    } catch {
      return [];
    }
  },

  async logVehicleEntry(plateNumber: string, snapshotUrl?: string) {
    const response = await fetch(`${API_BASE_URL}/parking/entry`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        plate_number: plateNumber,
        entry_snapshot_url: snapshotUrl
      })
    });
    return response.json();
  },

  async logVehicleExit(plateNumber: string, snapshotUrl?: string) {
    const response = await fetch(`${API_BASE_URL}/parking/exit`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        plate_number: plateNumber,
        exit_snapshot_url: snapshotUrl
      })
    });
    return response.json();
  },

  async getGuardActivity(guardName?: string, limit: number = 100): Promise<GuardActivity[]> {
    const url = new URL(`${API_BASE_URL}/guard/activity`);
    if (guardName) url.searchParams.append('guard_name', guardName);
    url.searchParams.append('limit', limit.toString());

    try {
      const response = await fetchWithTimeout(url.toString());
      if (!response.ok) return [];
      const data = await response.json().catch(() => ({}));
      return Array.isArray(data?.activities) ? data.activities : [];
    } catch {
      return [];
    }
  },

  async logGuardActivity(
    guardName: string,
    activityType: string,
    status: string = 'active',
    location?: string,
    snapshotUrl?: string,
    notes?: string
  ) {
    const response = await fetch(`${API_BASE_URL}/guard/activity`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        guard_name: guardName,
        activity_type: activityType,
        status,
        location,
        snapshot_url: snapshotUrl,
        notes
      })
    });
    return response.json();
  },

  async getGuardStatus(guardName: string) {
    const response = await fetch(`${API_BASE_URL}/guard/status/${guardName}`);
    return response.json();
  },

  async checkGuardInactivity() {
    const response = await fetch(`${API_BASE_URL}/guard/check-inactivity`);
    return response.json();
  },

  async getActiveAlerts(): Promise<SystemAlert[]> {
    try {
      const response = await fetchWithTimeout(`${API_BASE_URL}/alerts/active`);
      if (!response.ok) return [];
      const data = await response.json().catch(() => ({}));
      return Array.isArray(data?.alerts) ? data.alerts : [];
    } catch {
      return [];
    }
  },

  async createAlert(alertType: string, severity: string, message: string, metadata?: Record<string, unknown>) {
    const response = await fetch(`${API_BASE_URL}/alerts`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        alert_type: alertType,
        severity,
        message,
        metadata
      })
    });
    return response.json();
  },

  async resolveAlert(alertId: string, resolvedBy: string) {
    const response = await fetch(`${API_BASE_URL}/alerts/resolve`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        alert_id: alertId,
        resolved_by: resolvedBy
      })
    });
    return response.json();
  },

  async getStatistics(): Promise<Statistics> {
    try {
      const response = await fetchWithTimeout(`${API_BASE_URL}/stats`);
      if (!response.ok) {
        return { vehicles_inside: 0, active_alerts: 0, inactive_guards: 0, timestamp: new Date().toISOString() };
      }
      const data = await response.json().catch(() => ({}));
      const stats = data?.stats;
      return stats ?? { vehicles_inside: 0, active_alerts: 0, inactive_guards: 0, timestamp: new Date().toISOString() };
    } catch {
      return { vehicles_inside: 0, active_alerts: 0, inactive_guards: 0, timestamp: new Date().toISOString() };
    }
  },

  async uploadSnapshot(file: File): Promise<{ url: string; filename: string }> {
    const formData = new FormData();
    formData.append('file', file);

    const response = await fetch(`${API_BASE_URL}/upload-snapshot`, {
      method: 'POST',
      body: formData
    });
    return response.json();
  },

  async processVideo(file: File, mode: 'entry' | 'exit' = 'entry'):
    Promise<{ success: boolean; mode: string; detections: Detection[]; error?: string }>
  {
    // Validate file type on client side
    const validExtensions = ['.mp4', '.avi', '.mov', '.wmv', '.webm', '.mpeg', '.mpg', '.mkv', '.m4v'];
    const fileExtension = '.' + file.name.split('.').pop()?.toLowerCase();
    
    if (!validExtensions.includes(fileExtension)) {
      return {
        success: false,
        mode,
        detections: [],
        error: `Unsupported file type. Please upload a video file (${validExtensions.join(', ')})`
      };
    }

    const formData = new FormData();
    formData.append('file', file);
    try {
      // Use longer timeout for video uploads (5 minutes for model loading + processing)
      const response = await fetchWithTimeout(
        `${API_BASE_URL}/process-video?mode=${mode}`,
        {
          method: 'POST',
          body: formData
        },
        300000 // 5 minute timeout for video processing (model loading can take 30-60s)
      );
      
      if (!response.ok) {
        const errorData = await response.json().catch(() => ({ detail: 'Unknown error' }));
        return {
          success: false,
          mode,
          detections: [],
          error: errorData.detail || `Server error: ${response.status} ${response.statusText}`
        };
      }
      
      const data = await response.json().catch(() => ({}));
      return {
        success: Boolean(data?.success),
        mode: String(data?.mode ?? mode),
        detections: Array.isArray(data?.detections) ? data.detections : []
      };
    } catch (error: unknown) {
      const errorMessage = error instanceof Error ? error.message : String(error);
      if (errorMessage.includes('Failed to fetch') || errorMessage.includes('NetworkError')) {
        return {
          success: false,
          mode,
          detections: [],
          error: 'Cannot connect to server. Please make sure the backend server is running on http://localhost:8000'
        };
      }
      return {
        success: false,
        mode,
        detections: [],
        error: errorMessage || 'Upload failed due to a network error'
      };
    }
  }
};
