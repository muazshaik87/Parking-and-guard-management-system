/*
  # Automatic Vehicle Recognition & Parking + Guard Monitoring System
  # Database Schema for Supabase PostgreSQL

  ## Overview
  This schema creates the complete database for a parking management and security system.

  Run this SQL in your Supabase SQL Editor to set up the database.
*/

-- Create updated_at trigger function
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
  NEW.updated_at = now();
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Create vehicles table
CREATE TABLE IF NOT EXISTS vehicles (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  plate_number text UNIQUE NOT NULL,
  first_seen timestamptz DEFAULT now(),
  last_seen timestamptz DEFAULT now(),
  total_visits integer DEFAULT 0,
  notes text,
  created_at timestamptz DEFAULT now(),
  updated_at timestamptz DEFAULT now()
);

-- Create parking_sessions table
CREATE TABLE IF NOT EXISTS parking_sessions (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  vehicle_id uuid REFERENCES vehicles(id) ON DELETE CASCADE,
  plate_number text NOT NULL,
  entry_time timestamptz DEFAULT now(),
  exit_time timestamptz,
  duration_minutes integer,
  entry_snapshot_url text,
  exit_snapshot_url text,
  status text DEFAULT 'inside' CHECK (status IN ('inside', 'exited', 'unknown')),
  created_at timestamptz DEFAULT now(),
  updated_at timestamptz DEFAULT now()
);

-- Create guard_activity table
CREATE TABLE IF NOT EXISTS guard_activity (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  guard_name text NOT NULL,
  activity_type text NOT NULL CHECK (activity_type IN ('check_in', 'acknowledgment', 'presence_detected', 'alert', 'manual_entry')),
  status text NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'inactive', 'alert')),
  timestamp timestamptz DEFAULT now(),
  location text,
  snapshot_url text,
  notes text,
  created_at timestamptz DEFAULT now()
);

-- Create system_alerts table
CREATE TABLE IF NOT EXISTS system_alerts (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  alert_type text NOT NULL CHECK (alert_type IN ('guard_inactive', 'system_error', 'suspicious_activity', 'other')),
  severity text NOT NULL DEFAULT 'medium' CHECK (severity IN ('low', 'medium', 'high', 'critical')),
  message text NOT NULL,
  resolved boolean DEFAULT false,
  resolved_at timestamptz,
  resolved_by text,
  metadata jsonb,
  created_at timestamptz DEFAULT now()
);

-- Create indexes for performance
CREATE INDEX IF NOT EXISTS idx_vehicles_plate_number ON vehicles(plate_number);
CREATE INDEX IF NOT EXISTS idx_parking_sessions_status ON parking_sessions(status);
CREATE INDEX IF NOT EXISTS idx_parking_sessions_vehicle_id ON parking_sessions(vehicle_id);
CREATE INDEX IF NOT EXISTS idx_parking_sessions_entry_time ON parking_sessions(entry_time DESC);
CREATE INDEX IF NOT EXISTS idx_guard_activity_timestamp ON guard_activity(timestamp DESC);
CREATE INDEX IF NOT EXISTS idx_guard_activity_guard_name ON guard_activity(guard_name);
CREATE INDEX IF NOT EXISTS idx_system_alerts_resolved ON system_alerts(resolved, created_at DESC);

-- Create triggers for updated_at
DROP TRIGGER IF EXISTS update_vehicles_updated_at ON vehicles;
CREATE TRIGGER update_vehicles_updated_at
  BEFORE UPDATE ON vehicles
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at_column();

DROP TRIGGER IF EXISTS update_parking_sessions_updated_at ON parking_sessions;
CREATE TRIGGER update_parking_sessions_updated_at
  BEFORE UPDATE ON parking_sessions
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at_column();

-- Enable Row Level Security
ALTER TABLE vehicles ENABLE ROW LEVEL SECURITY;
ALTER TABLE parking_sessions ENABLE ROW LEVEL SECURITY;
ALTER TABLE guard_activity ENABLE ROW LEVEL SECURITY;
ALTER TABLE system_alerts ENABLE ROW LEVEL SECURITY;

-- RLS Policies for authenticated users (read access)
CREATE POLICY "Authenticated users can read vehicles"
  ON vehicles FOR SELECT
  TO authenticated
  USING (true);

CREATE POLICY "Authenticated users can read parking sessions"
  ON parking_sessions FOR SELECT
  TO authenticated
  USING (true);

CREATE POLICY "Authenticated users can read guard activity"
  ON guard_activity FOR SELECT
  TO authenticated
  USING (true);

CREATE POLICY "Authenticated users can read alerts"
  ON system_alerts FOR SELECT
  TO authenticated
  USING (true);

-- RLS Policies for service role (full access via API)
CREATE POLICY "Service role can manage vehicles"
  ON vehicles FOR ALL
  TO service_role
  USING (true)
  WITH CHECK (true);

CREATE POLICY "Service role can manage parking sessions"
  ON parking_sessions FOR ALL
  TO service_role
  USING (true)
  WITH CHECK (true);

CREATE POLICY "Service role can manage guard activity"
  ON guard_activity FOR ALL
  TO service_role
  USING (true)
  WITH CHECK (true);

CREATE POLICY "Service role can manage alerts"
  ON system_alerts FOR ALL
  TO service_role
  USING (true)
  WITH CHECK (true);

-- Helper function to get current vehicles
CREATE OR REPLACE FUNCTION get_vehicles_inside()
RETURNS TABLE (
  session_id uuid,
  plate_number text,
  entry_time timestamptz,
  duration_minutes integer,
  entry_snapshot_url text
) AS $$
BEGIN
  RETURN QUERY
  SELECT
    ps.id,
    ps.plate_number,
    ps.entry_time,
    EXTRACT(EPOCH FROM (now() - ps.entry_time))::integer / 60 as duration_minutes,
    ps.entry_snapshot_url
  FROM parking_sessions ps
  WHERE ps.status = 'inside'
  ORDER BY ps.entry_time DESC;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Helper function to check guard inactivity
CREATE OR REPLACE FUNCTION check_guard_inactivity(inactivity_threshold_minutes integer DEFAULT 30)
RETURNS TABLE (
  guard_name text,
  last_activity timestamptz,
  minutes_inactive integer
) AS $$
BEGIN
  RETURN QUERY
  WITH latest_activity AS (
    SELECT
      ga.guard_name,
      MAX(ga.timestamp) as last_activity
    FROM guard_activity ga
    GROUP BY ga.guard_name
  )
  SELECT
    la.guard_name,
    la.last_activity,
    EXTRACT(EPOCH FROM (now() - la.last_activity))::integer / 60 as minutes_inactive
  FROM latest_activity la
  WHERE EXTRACT(EPOCH FROM (now() - la.last_activity))::integer / 60 > inactivity_threshold_minutes
  ORDER BY minutes_inactive DESC;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;
