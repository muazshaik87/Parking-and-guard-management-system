# API Documentation
## Parking & Guard Monitoring System

Base URL: `http://localhost:8000/api`

---

## Vehicle Endpoints

### Log Vehicle Entry

**Endpoint:** `POST /api/parking/entry`

**Description:** Logs a vehicle entering the parking lot.

**Request Body:**
```json
{
  "plate_number": "ABC1234",
  "entry_snapshot_url": "/uploads/entry_ABC1234_20231215_143022.jpg"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Vehicle ABC1234 entry logged",
  "session": {
    "id": "uuid",
    "vehicle_id": "uuid",
    "plate_number": "ABC1234",
    "entry_time": "2023-12-15T14:30:22Z",
    "status": "inside"
  }
}
```

---

### Log Vehicle Exit

**Endpoint:** `POST /api/parking/exit`

**Description:** Logs a vehicle exiting the parking lot and calculates duration.

**Request Body:**
```json
{
  "plate_number": "ABC1234",
  "exit_snapshot_url": "/uploads/exit_ABC1234_20231215_163022.jpg"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Vehicle ABC1234 exit logged",
  "session": {
    "id": "uuid",
    "plate_number": "ABC1234",
    "exit_time": "2023-12-15T16:30:22Z",
    "duration_minutes": 120,
    "status": "exited"
  },
  "duration_minutes": 120
}
```

---

### Get Current Vehicles

**Endpoint:** `GET /api/parking/current`

**Description:** Returns all vehicles currently in the parking lot.

**Response:**
```json
{
  "success": true,
  "count": 3,
  "vehicles": [
    {
      "id": "uuid",
      "plate_number": "ABC1234",
      "entry_time": "2023-12-15T14:30:22Z",
      "current_duration_minutes": 45,
      "entry_snapshot_url": "/uploads/entry_ABC1234.jpg"
    }
  ]
}
```

---

### Get Parking History

**Endpoint:** `GET /api/parking/history`

**Query Parameters:**
- `plate_number` (optional): Filter by specific plate
- `limit` (optional): Max results (default: 100)

**Example:** `GET /api/parking/history?plate_number=ABC1234&limit=50`

**Response:**
```json
{
  "success": true,
  "count": 50,
  "history": [
    {
      "id": "uuid",
      "plate_number": "ABC1234",
      "entry_time": "2023-12-15T14:30:22Z",
      "exit_time": "2023-12-15T16:30:22Z",
      "duration_minutes": 120,
      "status": "exited"
    }
  ]
}
```

---

## Guard Endpoints

### Log Guard Activity

**Endpoint:** `POST /api/guard/activity`

**Description:** Logs guard activity (check-in, presence detection, etc.)

**Request Body:**
```json
{
  "guard_name": "Guard-01",
  "activity_type": "presence_detected",
  "status": "active",
  "location": "Main Gate",
  "snapshot_url": "/uploads/guard_presence.jpg",
  "notes": "Guard on duty"
}
```

**Activity Types:**
- `check_in`
- `acknowledgment`
- `presence_detected`
- `alert`
- `manual_entry`

**Status Values:**
- `active`
- `inactive`
- `alert`

**Response:**
```json
{
  "success": true,
  "message": "Guard activity logged for Guard-01",
  "activity": {
    "id": "uuid",
    "guard_name": "Guard-01",
    "activity_type": "presence_detected",
    "status": "active",
    "timestamp": "2023-12-15T14:30:22Z"
  }
}
```

---

### Get Guard Activity

**Endpoint:** `GET /api/guard/activity`

**Query Parameters:**
- `guard_name` (optional): Filter by specific guard
- `limit` (optional): Max results (default: 100)

**Response:**
```json
{
  "success": true,
  "count": 50,
  "activities": [
    {
      "id": "uuid",
      "guard_name": "Guard-01",
      "activity_type": "presence_detected",
      "status": "active",
      "timestamp": "2023-12-15T14:30:22Z",
      "location": "Main Gate"
    }
  ]
}
```

---

### Get Guard Status

**Endpoint:** `GET /api/guard/status/{guard_name}`

**Description:** Returns current status of a specific guard.

**Example:** `GET /api/guard/status/Guard-01`

**Response:**
```json
{
  "success": true,
  "guard_name": "Guard-01",
  "status": "active",
  "last_activity": {
    "id": "uuid",
    "activity_type": "presence_detected",
    "timestamp": "2023-12-15T14:30:22Z"
  },
  "minutes_since_activity": 5
}
```

---

### Check Guard Inactivity

**Endpoint:** `GET /api/guard/check-inactivity`

**Description:** Returns list of guards who have been inactive beyond threshold.

**Response:**
```json
{
  "success": true,
  "count": 1,
  "inactive_guards": [
    {
      "guard_name": "Guard-02",
      "last_activity": "2023-12-15T13:00:00Z",
      "minutes_inactive": 45
    }
  ]
}
```

---

## Alert Endpoints

### Create Alert

**Endpoint:** `POST /api/alerts`

**Description:** Creates a system alert.

**Request Body:**
```json
{
  "alert_type": "guard_inactive",
  "severity": "high",
  "message": "Guard-01 has been inactive for 45 minutes",
  "metadata": {
    "guard_name": "Guard-01",
    "location": "Main Gate"
  }
}
```

**Alert Types:**
- `guard_inactive`
- `system_error`
- `suspicious_activity`
- `other`

**Severity Levels:**
- `low`
- `medium`
- `high`
- `critical`

**Response:**
```json
{
  "success": true,
  "message": "Alert created",
  "alert": {
    "id": "uuid",
    "alert_type": "guard_inactive",
    "severity": "high",
    "message": "Guard-01 has been inactive for 45 minutes",
    "created_at": "2023-12-15T14:30:22Z"
  }
}
```

---

### Get Active Alerts

**Endpoint:** `GET /api/alerts/active`

**Description:** Returns all unresolved alerts.

**Response:**
```json
{
  "success": true,
  "count": 2,
  "alerts": [
    {
      "id": "uuid",
      "alert_type": "guard_inactive",
      "severity": "high",
      "message": "Guard-01 inactive",
      "resolved": false,
      "created_at": "2023-12-15T14:30:22Z"
    }
  ]
}
```

---

### Resolve Alert

**Endpoint:** `POST /api/alerts/resolve`

**Description:** Marks an alert as resolved.

**Request Body:**
```json
{
  "alert_id": "uuid",
  "resolved_by": "admin"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Alert resolved",
  "alert": {
    "id": "uuid",
    "resolved": true,
    "resolved_at": "2023-12-15T14:35:22Z",
    "resolved_by": "admin"
  }
}
```

---

## Statistics Endpoints

### Get System Statistics

**Endpoint:** `GET /api/stats`

**Description:** Returns overall system statistics.

**Response:**
```json
{
  "success": true,
  "stats": {
    "vehicles_inside": 12,
    "active_alerts": 2,
    "inactive_guards": 1,
    "timestamp": "2023-12-15T14:30:22Z"
  }
}
```

---

## Utility Endpoints

### Upload Snapshot

**Endpoint:** `POST /api/upload-snapshot`

**Description:** Uploads an image file and returns URL.

**Request:** Multipart form data with file

**Response:**
```json
{
  "url": "/uploads/20231215_143022_snapshot.jpg",
  "filename": "20231215_143022_snapshot.jpg"
}
```

---

## Error Responses

All endpoints return standard error format:

```json
{
  "detail": "Error message description"
}
```

**Common HTTP Status Codes:**
- `200` - Success
- `400` - Bad Request
- `404` - Not Found
- `500` - Internal Server Error

---

## Rate Limiting

Currently no rate limiting is implemented. For production:
- Implement rate limiting per IP
- Add authentication tokens
- Monitor API usage

---

## Authentication

Current version uses service role key from Supabase. For production:
- Implement JWT authentication
- Add API key management
- Set up user roles and permissions

---

## CORS

CORS is enabled for all origins (`*`). For production:
- Restrict to specific domains
- Add proper authentication
- Implement HTTPS

---

## WebSocket Support

Future enhancement: Real-time updates via WebSockets
- Live vehicle tracking
- Instant alert notifications
- Real-time guard status
