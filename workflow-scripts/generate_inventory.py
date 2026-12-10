import yaml
import os


target_cloud = os.environ.get('TARGET_CLOUD', 'gcp')

config_path = f'../inventory/{target_cloud}/infrastructure.yml'

with open(config_path, 'r') as f:
    config = yaml.safe_load(f)

with open('inventory.ini', 'w') as f:
    f.write("[database]\n")
    f.write(f"{config['database_config']['target_host']}\n\n")
    
    f.write("[frontend]\n")
    for host in config['frontend_config']['target_hosts']:
        f.write(f"{host}\n")
    f.write("\n")
    
    if config['global_settings']['setup_lb']:
        f.write("[loadbalancer]\n")
        f.write(f"{config['lb_config']['target_host']}\n\n")
    if target_cloud == 'gcp':
        f.write("[all:vars]\n")
        f.write("ansible_user=ubuntu\n")
        f.write("ansible_ssh_private_key_file=~/.ssh/google_compute_engine\n")
        f.write("ansible_host=127.0.0.1\n")
        f.write("ansible_port=2222\n")
        f.write("ansible_ssh_common_args='-o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null'\n")
