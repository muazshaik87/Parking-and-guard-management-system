export interface Vehicle {
  id: string;
  plate_number: string;
  first_seen: string;
  last_seen: string;
  total_visits: number;
  notes?: string;
  created_at: string;
  updated_at: string;
}

export interface ParkingSession {
  id: string;
  vehicle_id: string;
  plate_number: string;
  entry_time: string;
  exit_time?: string;
  duration_minutes?: number;
  duration_seconds?: number;
  current_duration_minutes?: number;
  current_duration_seconds?: number;
  entry_snapshot_url?: string;
  exit_snapshot_url?: string;
  status: 'inside' | 'exited' | 'unknown';
  created_at: string;
  updated_at: string;
}

export interface GuardActivity {
  id: string;
  guard_name: string;
  activity_type: 'check_in' | 'acknowledgment' | 'presence_detected' | 'alert' | 'manual_entry';
  status: 'active' | 'inactive' | 'alert';
  timestamp: string;
  location?: string;
  snapshot_url?: string;
  notes?: string;
  created_at: string;
}

export interface SystemAlert {
  id: string;
  alert_type: 'guard_inactive' | 'system_error' | 'suspicious_activity' | 'other';
  severity: 'low' | 'medium' | 'high' | 'critical';
  message: string;
  resolved: boolean;
  resolved_at?: string;
  resolved_by?: string;
  metadata?: Record<string, unknown>;
  created_at: string;
}

export interface Statistics {
  vehicles_inside: number;
  active_alerts: number;
  inactive_guards: number;
  timestamp: string;
}

export interface Detection {
  plate_number: string;
  snapshot_url: string;
  bbox?: [number, number, number, number];
}
