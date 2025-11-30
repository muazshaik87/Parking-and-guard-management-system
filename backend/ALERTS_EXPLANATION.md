# Active Alerts System - Explanation

## 📋 What are Active Alerts?

**Active Alerts** are system notifications that inform you about important events or issues that require attention in your parking and guard monitoring system.

---

## 🎯 Purpose

Active alerts help you:
- **Monitor system health**: Know when something needs attention
- **Track security issues**: Be alerted about guard inactivity
- **Stay informed**: Get notified about important events
- **Take action**: Resolve issues quickly

---

## 🔔 Types of Alerts

The system can create alerts for various situations:

### 1. **Guard Inactivity Alerts** (Automatic)
- **When**: A guard hasn't been detected or logged activity for a certain period (default: 30 minutes)
- **Severity**: Usually "high" or "critical"
- **Purpose**: Ensure security guards are present and active
- **Example**: "Guard John has been inactive for 35 minutes"

### 2. **Custom Alerts** (Manual)
- **When**: Created via API or monitoring scripts
- **Types**: Can be any type you define
- **Severity**: critical, high, medium, or low
- **Purpose**: Notify about any custom events

---

## 📊 Alert Properties

Each alert has:
- **ID**: Unique identifier
- **Type**: What kind of alert (e.g., "guard_inactive", "system_error")
- **Severity**: How urgent (critical, high, medium, low)
- **Message**: Description of the alert
- **Status**: Active (unresolved) or Resolved
- **Created At**: When the alert was created
- **Resolved At**: When it was resolved (if resolved)
- **Resolved By**: Who resolved it

---

## 🎨 Alert Severity Levels

### 🔴 **Critical** (Red)
- Most urgent alerts
- Requires immediate attention
- Example: Security breach, system failure

### 🟠 **High** (Orange)
- Important issues
- Should be addressed soon
- Example: Guard inactive for extended period

### 🟡 **Medium** (Amber/Yellow)
- Moderate importance
- Should be reviewed
- Example: Unusual activity detected

### 🟢 **Low** (Yellow)
- Informational
- Can be reviewed when convenient
- Example: Routine maintenance reminder

---

## 📍 Where You See Alerts

### 1. **Dashboard Statistics Card**
- Shows count of active alerts
- Quick overview at the top

### 2. **Active Alerts Panel**
- Full list of all active alerts
- Shows details, severity, and timestamp
- Allows you to resolve alerts

### 3. **API Endpoints**
- `/api/alerts/active` - Get all active alerts
- `/api/alerts` - Create new alert
- `/api/alerts/resolve` - Resolve an alert

---

## 🔄 How Alerts Work

### Automatic Alert Creation

1. **Guard Monitoring Script** (`guard_presence_monitor.py`):
   - Monitors guard activity
   - Checks if guards are inactive
   - Creates alerts automatically when threshold is exceeded

2. **System Checks**:
   - Periodically checks guard status
   - Compares last activity time with threshold
   - Creates alert if inactive too long

### Manual Alert Creation

You can create alerts via API:

```bash
POST /api/alerts
{
  "alert_type": "custom_event",
  "severity": "medium",
  "message": "Your custom message here",
  "metadata": {}
}
```

---

## ✅ Resolving Alerts

### In the Dashboard:
1. Click the **"Resolve"** button on any alert
2. Alert is marked as resolved
3. It disappears from active alerts list

### Via API:
```bash
POST /api/alerts/resolve
{
  "alert_id": "alt_123",
  "resolved_by": "admin"
}
```

---

## 📈 Alert Statistics

The dashboard shows:
- **Active Alerts Count**: Number of unresolved alerts
- **Inactive Guards**: Guards who haven't been active recently
- **Vehicles Inside**: Current vehicles in parking lot

---

## 🔧 Configuration

### Guard Inactivity Threshold

Set in `config.py` or `.env`:
```python
guard_inactivity_threshold_minutes = 30  # Default: 30 minutes
```

This determines how long a guard can be inactive before an alert is created.

---

## 💡 Example Scenarios

### Scenario 1: Guard Not Present
- **Time**: Guard hasn't logged activity for 35 minutes
- **Alert Created**: "Guard John inactive for 35 minutes"
- **Severity**: High
- **Action**: Check guard status, investigate

### Scenario 2: System Issue
- **Event**: Database connection failed
- **Alert Created**: "Database connection error"
- **Severity**: Critical
- **Action**: Fix database connection

### Scenario 3: Unusual Activity
- **Event**: Multiple vehicles entering rapidly
- **Alert Created**: "Unusual traffic pattern detected"
- **Severity**: Medium
- **Action**: Review and investigate

---

## 🎯 Current Status

If you see **"0 active alerts"**:
- ✅ All systems normal
- ✅ No issues requiring attention
- ✅ Guards are active (if monitoring)

If you see alerts:
- ⚠️ Review each alert
- 🔍 Check the details
- ✅ Resolve when addressed

---

## 📝 Summary

**Active Alerts** = System notifications about:
- Guard inactivity
- Security issues
- System problems
- Custom events

They help you:
- Stay informed
- Take quick action
- Monitor system health
- Ensure security

---

**The alert system is designed to keep you informed and help maintain security and system reliability!** 🛡️

