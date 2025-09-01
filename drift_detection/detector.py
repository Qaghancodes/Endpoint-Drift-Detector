def detect_drift(baseline_config, current_config):
    drifted_endpoints = []
    
    for endpoint, baseline_settings in baseline_config.items():
        current_settings = current_config.get(endpoint)
        
        if current_settings is None:
            drifted_endpoints.append({
                'endpoint': endpoint,
                'status': 'missing',
                'baseline': baseline_settings,
                'current': None
            })
            continue
        
        for key, baseline_value in baseline_settings.items():
            current_value = current_settings.get(key)
            if current_value != baseline_value:
                drifted_endpoints.append({
                    'endpoint': endpoint,
                    'status': 'drifted',
                    'baseline': {key: baseline_value},
                    'current': {key: current_value}
                })
                break
    
    return drifted_endpoints

def generate_alerts(drifted_endpoints):
    alerts = []
    for drift in drifted_endpoints:
        alerts.append(f"Alert: Endpoint '{drift['endpoint']}' has drifted. Baseline: {drift['baseline']}, Current: {drift['current']}")
    return alerts