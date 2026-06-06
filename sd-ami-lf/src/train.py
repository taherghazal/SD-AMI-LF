from pathlib import Path
import argparse
import yaml


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', type=str, default='configs/experiment.yaml')
    args = parser.parse_args()
    with open(args.config, 'r') as f:
        cfg = yaml.safe_load(f)
    print({'status': 'project scaffold ready', 'config': cfg['project']['name']})

if __name__ == '__main__':
    main()
