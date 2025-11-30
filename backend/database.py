from supabase import create_client, Client
from config import settings
from typing import Optional, List, Dict, Any
from datetime import datetime, timezone

class DatabaseManager:
    def __init__(self):
        self.use_memory = not (settings.supabase_url and settings.supabase_key)
        self.client: Optional[Client] = None
        # In-memory stores for fallback mode
        self.memory = {
            "vehicles": [],
            "parking_sessions": [],
            "guard_activity": [],
            "system_alerts": []
        }
        if not self.use_memory:
            self.client = create_client(settings.supabase_url, settings.supabase_key)  # type: ignore

    async def get_or_create_vehicle(self, plate_number: str) -> Dict[str, Any]:
        if self.use_memory:
            for v in self.memory["vehicles"]:
                if v["plate_number"] == plate_number:
                    v["last_seen"] = datetime.now(timezone.utc).isoformat()
                    v["total_visits"] += 1
                    return v
            new_v = {
                "id": f"veh_{len(self.memory['vehicles'])+1}",
                "plate_number": plate_number,
                "first_seen": datetime.now(timezone.utc).isoformat(),
                "last_seen": datetime.now(timezone.utc).isoformat(),
                "total_visits": 1,
                "created_at": datetime.now(timezone.utc).isoformat(),
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
            self.memory["vehicles"].append(new_v)
            return new_v
        result = self.client.table("vehicles").select("*").eq("plate_number", plate_number).maybe_single().execute()  # type: ignore
        if result.data:
            self.client.table("vehicles").update({  # type: ignore
                "last_seen": datetime.now(timezone.utc).isoformat(),
                "total_visits": result.data["total_visits"] + 1
            }).eq("id", result.data["id"]).execute()
            return result.data
        new_vehicle = self.client.table("vehicles").insert({  # type: ignore
            "plate_number": plate_number,
            "first_seen": datetime.now(timezone.utc).isoformat(),
            "last_seen": datetime.now(timezone.utc).isoformat(),
            "total_visits": 1
        }).execute()
        return new_vehicle.data[0]

    async def create_parking_entry(
        self,
        vehicle_id: str,
        plate_number: str,
        entry_snapshot_url: Optional[str] = None
    ) -> Dict[str, Any]:
        if self.use_memory:
            for s in self.memory["parking_sessions"]:
                if s["plate_number"] == plate_number and s["status"] == "inside":
                    return s
            new_s = {
                "id": f"sess_{len(self.memory['parking_sessions'])+1}",
                "vehicle_id": vehicle_id,
                "plate_number": plate_number,
                "entry_time": datetime.now(timezone.utc).isoformat(),
                "entry_snapshot_url": entry_snapshot_url,
                "status": "inside",
                "created_at": datetime.now(timezone.utc).isoformat(),
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
            self.memory["parking_sessions"].append(new_s)
            return new_s
        active_session = self.client.table("parking_sessions").select("*").eq("plate_number", plate_number).eq("status", "inside").maybe_single().execute()  # type: ignore
        if active_session.data:
            return active_session.data
        session = self.client.table("parking_sessions").insert({  # type: ignore
            "vehicle_id": vehicle_id,
            "plate_number": plate_number,
            "entry_time": datetime.now(timezone.utc).isoformat(),
            "entry_snapshot_url": entry_snapshot_url,
            "status": "inside"
        }).execute()
        return session.data[0]

    async def create_parking_exit(
        self,
        plate_number: str,
        exit_snapshot_url: Optional[str] = None
    ) -> Optional[Dict[str, Any]]:
        if self.use_memory:
            for s in self.memory["parking_sessions"]:
                if s["plate_number"] == plate_number and s["status"] == "inside":
                    entry_time_str = s["entry_time"]
                    # Ensure entry_time is timezone-aware (UTC)
                    if "Z" in entry_time_str:
                        entry_time = datetime.fromisoformat(entry_time_str.replace("Z", "+00:00"))
                    elif "+" in entry_time_str or entry_time_str.count("-") > 2:
                        entry_time = datetime.fromisoformat(entry_time_str)
                    else:
                        # Naive datetime, assume UTC
                        entry_time = datetime.fromisoformat(entry_time_str).replace(tzinfo=timezone.utc)
                    
                    exit_time = datetime.now(timezone.utc)
                    s["exit_time"] = exit_time.isoformat()
                    s["exit_snapshot_url"] = exit_snapshot_url
                    # Calculate duration in seconds for precise display
                    duration_seconds = int((exit_time - entry_time).total_seconds())
                    s["duration_seconds"] = max(1, duration_seconds)  # At least 1 second
                    s["duration_minutes"] = round(duration_seconds / 60)  # Keep for backward compatibility
                    s["status"] = "exited"
                    s["updated_at"] = datetime.now(timezone.utc).isoformat()
                    return s
            return None
        active_session = self.client.table("parking_sessions").select("*").eq("plate_number", plate_number).eq("status", "inside").maybe_single().execute()  # type: ignore
        if not active_session.data:
            return None
        session = active_session.data
        entry_time_str = session["entry_time"]
        # Ensure entry_time is timezone-aware (UTC)
        if "Z" in entry_time_str:
            entry_time = datetime.fromisoformat(entry_time_str.replace("Z", "+00:00"))
        elif "+" in entry_time_str or entry_time_str.count("-") > 2:
            entry_time = datetime.fromisoformat(entry_time_str)
        else:
            # Naive datetime, assume UTC
            entry_time = datetime.fromisoformat(entry_time_str).replace(tzinfo=timezone.utc)
        
        exit_time = datetime.now(timezone.utc)
        # Calculate duration in seconds for precise display
        duration_seconds = int((exit_time - entry_time).total_seconds())
        duration_seconds = max(1, duration_seconds)  # At least 1 second
        duration_minutes = round(duration_seconds / 60)  # Keep for backward compatibility
        updated = self.client.table("parking_sessions").update({  # type: ignore
            "exit_time": exit_time.isoformat(),
            "exit_snapshot_url": exit_snapshot_url,
            "duration_seconds": duration_seconds,
            "duration_minutes": duration_minutes,
            "status": "exited"
        }).eq("id", session["id"]).execute()
        return updated.data[0]

    async def get_vehicles_inside(self) -> List[Dict[str, Any]]:
        if self.use_memory:
            sessions = [s for s in self.memory["parking_sessions"] if s.get("status") == "inside"]
            sessions.sort(key=lambda s: s.get("entry_time", ""), reverse=True)
            for session in sessions:
                entry_time_str = session["entry_time"]
                if "Z" in entry_time_str:
                    entry_time = datetime.fromisoformat(entry_time_str.replace("Z", "+00:00"))
                elif "+" in entry_time_str or entry_time_str.count("-") > 2:
                    entry_time = datetime.fromisoformat(entry_time_str)
                else:
                    entry_time = datetime.fromisoformat(entry_time_str).replace(tzinfo=timezone.utc)
                
                duration_seconds = int((datetime.now(timezone.utc) - entry_time).total_seconds())
                session["current_duration_seconds"] = max(0, duration_seconds)
                session["current_duration_minutes"] = round(duration_seconds / 60)  # Keep for backward compatibility
            return sessions
        result = self.client.table("parking_sessions").select("*").eq("status", "inside").order("entry_time", desc=True).execute()  # type: ignore
        for session in result.data:
            entry_time_str = session["entry_time"]
            if "Z" in entry_time_str:
                entry_time = datetime.fromisoformat(entry_time_str.replace("Z", "+00:00"))
            elif "+" in entry_time_str or entry_time_str.count("-") > 2:
                entry_time = datetime.fromisoformat(entry_time_str)
            else:
                entry_time = datetime.fromisoformat(entry_time_str).replace(tzinfo=timezone.utc)
            
            duration_seconds = int((datetime.now(timezone.utc) - entry_time).total_seconds())
            session["current_duration_seconds"] = max(0, duration_seconds)
            session["current_duration_minutes"] = round(duration_seconds / 60)  # Keep for backward compatibility
        return result.data

    async def get_parking_history(
        self,
        plate_number: Optional[str] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        if self.use_memory:
            items = list(self.memory["parking_sessions"])
            if plate_number:
                items = [s for s in items if s.get("plate_number") == plate_number]
            items.sort(key=lambda s: s.get("entry_time", ""), reverse=True)
            return items[:limit]
        query = self.client.table("parking_sessions").select("*")  # type: ignore
        if plate_number:
            query = query.eq("plate_number", plate_number)
        result = query.order("entry_time", desc=True).limit(limit).execute()
        return result.data

    async def log_guard_activity(
        self,
        guard_name: str,
        activity_type: str,
        status: str = "active",
        location: Optional[str] = None,
        snapshot_url: Optional[str] = None,
        notes: Optional[str] = None
    ) -> Dict[str, Any]:
        if self.use_memory:
            new_a = {
                "id": f"act_{len(self.memory['guard_activity'])+1}",
                "guard_name": guard_name,
                "activity_type": activity_type,
                "status": status,
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "location": location,
                "snapshot_url": snapshot_url,
                "notes": notes
            }
            self.memory["guard_activity"].append(new_a)
            return new_a
        activity = self.client.table("guard_activity").insert({  # type: ignore
            "guard_name": guard_name,
            "activity_type": activity_type,
            "status": status,
            "timestamp": datetime.utcnow().isoformat(),
            "location": location,
            "snapshot_url": snapshot_url,
            "notes": notes
        }).execute()
        return activity.data[0]

    async def get_guard_activity(
        self,
        guard_name: Optional[str] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        if self.use_memory:
            items = list(self.memory["guard_activity"])
            if guard_name:
                items = [a for a in items if a.get("guard_name") == guard_name]
            items.sort(key=lambda a: a.get("timestamp", ""), reverse=True)
            return items[:limit]
        query = self.client.table("guard_activity").select("*")  # type: ignore
        if guard_name:
            query = query.eq("guard_name", guard_name)
        result = query.order("timestamp", desc=True).limit(limit).execute()
        return result.data

    async def get_latest_guard_activity(self, guard_name: str) -> Optional[Dict[str, Any]]:
        if self.use_memory:
            items = [a for a in self.memory["guard_activity"] if a.get("guard_name") == guard_name]
            items.sort(key=lambda a: a.get("timestamp", ""), reverse=True)
            return items[0] if items else None
        result = self.client.table("guard_activity").select("*").eq("guard_name", guard_name).order("timestamp", desc=True).limit(1).maybe_single().execute()  # type: ignore
        return result.data

    async def check_guard_inactivity(self, threshold_minutes: int = 30) -> List[Dict[str, Any]]:
        if self.use_memory:
            return []
        result = self.client.rpc("check_guard_inactivity", {"inactivity_threshold_minutes": threshold_minutes}).execute()  # type: ignore
        return result.data if result.data else []

    async def create_alert(
        self,
        alert_type: str,
        severity: str,
        message: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        if self.use_memory:
            new_alert = {
                "id": f"alt_{len(self.memory['system_alerts'])+1}",
                "alert_type": alert_type,
                "severity": severity,
                "message": message,
                "metadata": metadata,
                "resolved": False,
                "created_at": datetime.now(timezone.utc).isoformat()
            }
            self.memory["system_alerts"].append(new_alert)
            return new_alert
        alert = self.client.table("system_alerts").insert({  # type: ignore
            "alert_type": alert_type,
            "severity": severity,
            "message": message,
            "metadata": metadata,
            "resolved": False,
            "created_at": datetime.utcnow().isoformat()
        }).execute()
        return alert.data[0]

    async def get_active_alerts(self) -> List[Dict[str, Any]]:
        if self.use_memory:
            items = [a for a in self.memory["system_alerts"] if a.get("resolved") is False]
            items.sort(key=lambda a: a.get("created_at", ""), reverse=True)
            return items
        result = self.client.table("system_alerts").select("*").eq("resolved", False).order("created_at", desc=True).execute()  # type: ignore
        return result.data

    async def resolve_alert(self, alert_id: str, resolved_by: str) -> Dict[str, Any]:
        if self.use_memory:
            for a in self.memory["system_alerts"]:
                if a.get("id") == alert_id:
                    a["resolved"] = True
                    a["resolved_at"] = datetime.now(timezone.utc).isoformat()
                    a["resolved_by"] = resolved_by
                    return a
            return {"id": alert_id, "resolved": True, "resolved_by": resolved_by}
        updated = self.client.table("system_alerts").update({  # type: ignore
            "resolved": True,
            "resolved_at": datetime.now(timezone.utc).isoformat(),
            "resolved_by": resolved_by
        }).eq("id", alert_id).execute()
        return updated.data[0]

db = DatabaseManager()
