import sys
import os

# Adds 'src' to the path so Python can find your visualizer
sys.path.append(os.path.join(os.getcwd(), 'src'))

from visualizer import generate_all_charts

# Sample data for your charts
mock_data = {
    "protocol_distribution": {"HTTP": 360, "DNS": 75, "SSH": 135, "ICMP": 60, "Other": 50},
    "packets_per_interval": [(1708632000 + i*60, 20 + (i % 3)*50) for i in range(15)],
    "top_talkers": [("192.168.1.200", 200), ("10.0.0.99", 50), ("192.168.1.5", 45)],
    "bandwidth_by_source": {"192.168.1.200": 500000, "10.0.0.99": 15000}
}

print("📊 Creating your charts...")
generate_all_charts(mock_data, output_dir="my_finished_charts")
print("✅ SUCCESS! Go check the 'my_finished_charts' folder on the left!")