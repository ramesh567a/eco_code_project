import time
import psutil
import sys
import io

# --- CUSTOM GREEN TELEMETRY ENGINE CONSTANTS ---
DEFAULT_HARDWARE_TDP_WATTS = 45.0  
RAM_POWER_PER_GB_WATTS = 0.375    
REGIONAL_CARBON_INTENSITY = 708.0  

def run_and_measure_code(user_code_string):
    """
    Custom Telemetry Core Engine.
    Measures CPU, RAM, Time, and calculates carbon footprint via explicit formulas.
    """
    start_time = time.time()
    psutil.cpu_percent(interval=None) 
    initial_memory = psutil.virtual_memory().used
    
    output_buffer = io.StringIO()
    sys.stdout = output_buffer
    
    error_message = None
    try:
        local_scope = {}
        exec(user_code_string, {}, local_scope)
    except Exception as e:
        error_message = str(e)
    finally:
        sys.stdout = sys.__stdout__

    end_time = time.time()
    final_memory = psutil.virtual_memory().used
    peak_cpu_observed = psutil.cpu_percent(interval=None)

    execution_time_seconds = end_time - start_time
    execution_time_hours = execution_time_seconds / 3600.0
    
    ram_delta_gb = max(0.0, (final_memory - initial_memory) / (1024 ** 3))
    ram_usage_mb = ram_delta_gb * 1024.0
    
    if peak_cpu_observed < 0.5:
        peak_cpu_observed = 1.2
    
    computed_power_watts = ((peak_cpu_observed / 100.0) * DEFAULT_HARDWARE_TDP_WATTS) + (ram_delta_gb * RAM_POWER_PER_GB_WATTS)
    energy_consumed_kwh = (computed_power_watts / 1000.0) * execution_time_hours
    calculated_carbon_grams = energy_consumed_kwh * REGIONAL_CARBON_INTENSITY

    return {
        "execution_time": round(execution_time_seconds, 5),
        "cpu_usage": round(peak_cpu_observed, 2),
        "ram_usage": round(ram_usage_mb, 2),
        "carbon_emissions_g": round(calculated_carbon_grams, 6),
        "output": output_buffer.getvalue(),
        "error": error_message
    }