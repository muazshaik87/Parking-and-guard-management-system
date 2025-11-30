import { useState, useEffect } from 'react';
import { Camera, RefreshCw } from 'lucide-react';
import { api } from './api';
import { ParkingSession, GuardActivity, SystemAlert, Statistics, Detection } from './types';
import { StatisticsCards } from './components/StatisticsCards';
import { CurrentVehicles } from './components/CurrentVehicles';
import { ParkingHistory } from './components/ParkingHistory';
import { GuardMonitoring } from './components/GuardMonitoring';
import { AlertsPanel } from './components/AlertsPanel';

function App() {
  const [currentVehicles, setCurrentVehicles] = useState<ParkingSession[]>([]);
  const [parkingHistory, setParkingHistory] = useState<ParkingSession[]>([]);
  const [guardActivities, setGuardActivities] = useState<GuardActivity[]>([]);
  const [activeAlerts, setActiveAlerts] = useState<SystemAlert[]>([]);
  const [statistics, setStatistics] = useState<Statistics | null>(null);
  const [loading, setLoading] = useState(true);
  const [initialLoad, setInitialLoad] = useState(true);
  const [lastUpdate, setLastUpdate] = useState<Date>(new Date());
  const [uploading, setUploading] = useState(false);
  const [uploadDetections, setUploadDetections] = useState<Detection[]>([]);
  const [uploadMode, setUploadMode] = useState<'entry' | 'exit'>('entry');
  const [uploadMessage, setUploadMessage] = useState<string | null>(null);

  // Progressive loading - show UI immediately, load data in background
  const fetchAllData = async (showLoading = false) => {
    if (showLoading) {
      setLoading(true);
    }
    
    try {
      // Load critical data first (statistics and current vehicles)
      const statsPromise = api.getStatistics().catch(() => ({ vehicles_inside: 0, active_alerts: 0, inactive_guards: 0, timestamp: new Date().toISOString() }));
      const vehiclesPromise = api.getCurrentVehicles().catch(() => []);
      
      const [stats, vehicles] = await Promise.all([statsPromise, vehiclesPromise]);
      setStatistics(stats as Statistics);
      setCurrentVehicles(vehicles as ParkingSession[]);
      
      // Show UI after critical data loads
      if (initialLoad) {
        setInitialLoad(false);
        setLoading(false);
      }
      
      // Load less critical data in background
      const historyPromise = api.getParkingHistory(undefined, 50).catch(() => []);
      const activitiesPromise = api.getGuardActivity(undefined, 50).catch(() => []);
      const alertsPromise = api.getActiveAlerts().catch(() => []);
      
      const [history, activities, alerts] = await Promise.all([historyPromise, activitiesPromise, alertsPromise]);
      setParkingHistory(history as ParkingSession[]);
      setGuardActivities(activities as GuardActivity[]);
      setActiveAlerts(alerts as SystemAlert[]);
      
      setLastUpdate(new Date());
    } catch (error) {
      console.error('Failed to fetch data:', error);
      if (initialLoad) {
        setInitialLoad(false);
        setLoading(false);
      }
    } finally {
      if (showLoading) {
        setLoading(false);
      }
    }
  };

  useEffect(() => {
    // Start loading immediately but show UI quickly
    fetchAllData(true);

    const interval = setInterval(() => fetchAllData(false), 10000);

    return () => clearInterval(interval);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []); // fetchAllData is stable and doesn't need to be in deps

  const handleRefresh = () => {
    setLoading(true);
    fetchAllData();
  };

  const handleVideoUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    
    // Check file size (limit to 500MB)
    const maxSize = 500 * 1024 * 1024; // 500MB
    if (file.size > maxSize) {
      setUploadMessage('File too large. Please upload a video smaller than 500MB.');
      e.target.value = '';
      return;
    }
    
    setUploading(true);
    setUploadMessage('Processing video... This may take 1-3 minutes (models are loading). Please wait...');
    setUploadDetections([]);
    
    try {
      const result = await api.processVideo(file, uploadMode);
      setUploadDetections(result.detections);
      if (!result.success) {
        setUploadMessage(result.error || 'Upload failed. Please try a different video.');
      } else if (result.detections.length === 0) {
        setUploadMessage('Processed successfully but no license plates were detected.');
      } else {
        setUploadMessage(`Processed successfully. Detected ${result.detections.length} plate(s).`);
      }
      // refresh dashboard data after processing
      fetchAllData();
    } catch (err: unknown) {
      console.error('Upload failed', err);
      setUploadDetections([]);
      const errorMessage = err instanceof Error ? err.message : 'Upload failed due to a network or server error.';
      setUploadMessage(errorMessage);
    } finally {
      setUploading(false);
      e.target.value = '';
    }
  };

  // Show minimal loading only on very first load
  if (initialLoad && loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="w-16 h-16 bg-blue-100 rounded-full flex items-center justify-center mx-auto mb-4 animate-pulse">
            <Camera className="w-8 h-8 text-blue-600" />
          </div>
          <p className="text-gray-600 font-medium">Loading system data...</p>
          <p className="text-gray-400 text-sm mt-2">This may take a few seconds on first load</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white border-b border-gray-200 sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-blue-600 rounded-lg flex items-center justify-center">
                <Camera className="w-6 h-6 text-white" />
              </div>
              <div>
                <h1 className="text-xl font-bold text-gray-900">
                  Parking & Guard Monitoring System
                </h1>
                <p className="text-sm text-gray-500">
                  Last updated: {lastUpdate.toLocaleTimeString()}
                </p>
              </div>
            </div>
            <button
              onClick={handleRefresh}
              className="flex items-center gap-2 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
            >
              <RefreshCw className="w-4 h-4" />
              Refresh
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-6 py-8">
        <div className="bg-white rounded-xl shadow-sm p-4 border border-gray-100 mb-6">
          <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-3">
            <div className="flex items-center gap-3">
              <span className="text-sm text-gray-600">Process local video:</span>
              <select
                value={uploadMode}
                onChange={(e) => setUploadMode(e.target.value as 'entry' | 'exit')}
                className="border border-gray-300 rounded-md text-sm px-2 py-1"
              >
                <option value="entry">Entry</option>
                <option value="exit">Exit</option>
              </select>
              <input
                type="file"
                accept="video/*"
                onChange={handleVideoUpload}
                className="text-sm"
              />
            </div>
            {uploading && (
              <span className="text-sm text-blue-600">Processing video...</span>
            )}
          </div>
          {uploadMessage && (
            <div className={`mt-3 text-sm ${
              uploadMessage.includes('successfully') || uploadMessage.includes('Detected')
                ? 'text-green-700'
                : 'text-red-700'
            }`}>
              {uploadMessage}
            </div>
          )}
          {uploadDetections.length > 0 && (
            <div className="mt-4">
              <p className="text-sm font-medium text-gray-700 mb-2">Detections from last upload:</p>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {uploadDetections.map((d, idx) => (
                  <div key={idx} className="border rounded-lg p-3">
                    <p className="text-sm font-semibold">Plate: {d.plate_number}</p>
                    <img src={`http://localhost:8000${d.snapshot_url}`} alt={d.plate_number} className="mt-2 rounded" />
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
        {loading && !initialLoad && (
          <div className="mb-4 text-sm text-gray-500 flex items-center gap-2">
            <RefreshCw className="w-4 h-4 animate-spin" />
            Refreshing data...
          </div>
        )}
        
        <StatisticsCards stats={statistics} />

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
          <CurrentVehicles vehicles={currentVehicles} />
          <GuardMonitoring activities={guardActivities} />
        </div>

        {activeAlerts.length > 0 && (
          <div className="mb-6">
            <AlertsPanel alerts={activeAlerts} onAlertsChange={fetchAllData} />
          </div>
        )}

        <ParkingHistory history={parkingHistory} />
      </main>

      <footer className="bg-white border-t border-gray-200 mt-12">
        <div className="max-w-7xl mx-auto px-6 py-4">
          <p className="text-center text-sm text-gray-500">
            Automatic Vehicle Recognition & Guard Monitoring System
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
