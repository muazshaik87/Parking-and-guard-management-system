import { Clock, Car } from 'lucide-react';
import { ParkingSession } from '../types';
import { useState, useEffect } from 'react';

interface CurrentVehiclesProps {
  vehicles: ParkingSession[];
}

export function CurrentVehicles({ vehicles }: CurrentVehiclesProps) {
  const [currentTime, setCurrentTime] = useState(new Date());

  // Update current time every second for real-time duration calculation
  useEffect(() => {
    const interval = setInterval(() => {
      setCurrentTime(new Date());
    }, 1000); // Update every second

    return () => clearInterval(interval);
  }, []);

  const calculateDuration = (entryTime: string): number => {
    // Parse entry time
    let entryDate: Date;
    if (entryTime.endsWith('Z') || entryTime.includes('+') || entryTime.includes('-', 10)) {
      entryDate = new Date(entryTime);
    } else {
      entryDate = new Date(entryTime + (entryTime.includes('T') ? 'Z' : ''));
    }
    
    // Calculate difference in seconds
    const diffMs = currentTime.getTime() - entryDate.getTime();
    return Math.floor(diffMs / 1000);
  };

  const formatDuration = (totalSeconds: number) => {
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

  const formatTime = (timestamp: string) => {
    // Ensure timestamp is treated as UTC if it doesn't have timezone info
    let date: Date;
    if (timestamp.endsWith('Z') || timestamp.includes('+') || timestamp.includes('-', 10)) {
      date = new Date(timestamp);
    } else {
      // No timezone info, assume UTC and append 'Z'
      date = new Date(timestamp + (timestamp.includes('T') ? 'Z' : ''));
    }
    
    return date.toLocaleTimeString('en-US', {
      hour: '2-digit',
      minute: '2-digit',
      hour12: true,
      timeZone: Intl.DateTimeFormat().resolvedOptions().timeZone
    });
  };

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100">
      <div className="p-6 border-b border-gray-100">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
            <Car className="w-5 h-5 text-blue-600" />
          </div>
          <div>
            <h2 className="text-lg font-semibold text-gray-900">Vehicles Currently Inside</h2>
            <p className="text-sm text-gray-500">{vehicles.length} vehicle{vehicles.length !== 1 ? 's' : ''} in parking lot</p>
          </div>
        </div>
      </div>

      <div className="p-6">
        {vehicles.length === 0 ? (
          <div className="text-center py-12">
            <div className="w-16 h-16 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-4">
              <Car className="w-8 h-8 text-gray-400" />
            </div>
            <p className="text-gray-500 text-sm">No vehicles currently in parking lot</p>
          </div>
        ) : (
          <div className="space-y-3">
            {vehicles.map((vehicle) => (
              <div
                key={vehicle.id}
                className="flex items-center justify-between p-4 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors"
              >
                <div className="flex items-center gap-4">
                  <div className="w-12 h-12 bg-blue-600 rounded-lg flex items-center justify-center">
                    <span className="text-white font-bold text-sm">
                      {vehicle.plate_number.slice(0, 2)}
                    </span>
                  </div>
                  <div>
                    <p className="font-semibold text-gray-900">{vehicle.plate_number}</p>
                    <p className="text-sm text-gray-500">
                      Entry: {formatTime(vehicle.entry_time)}
                    </p>
                  </div>
                </div>
                <div className="flex items-center gap-2 text-gray-600">
                  <Clock className="w-4 h-4" />
                  <span className="font-medium">
                    {formatDuration(calculateDuration(vehicle.entry_time))}
                  </span>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
