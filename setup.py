#!/usr/bin/env python3
"""
Installation and Setup Script for Indian Railway App
Handles all dependencies and configuration
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

class SetupManager:
    def __init__(self):
        self.os_type = platform.system()
        self.project_dir = Path(__file__).parent.absolute()
        self.venv_dir = self.project_dir / 'venv'
        
    def print_header(self, text):
        """Print formatted header"""
        print(f"\n{'='*60}")
        print(f"  {text}")
        print(f"{'='*60}\n")
    
    def print_success(self, text):
        """Print success message"""
        print(f"✓ {text}")
    
    def print_error(self, text):
        """Print error message"""
        print(f"✗ {text}")
    
    def print_info(self, text):
        """Print info message"""
        print(f"ℹ {text}")
    
    def check_python_version(self):
        """Check if Python version is 3.8+"""
        self.print_header("Checking Python Version")
        version = sys.version_info
        if version.major == 3 and version.minor >= 8:
            self.print_success(f"Python {version.major}.{version.minor}.{version.micro} detected")
            return True
        else:
            self.print_error(f"Python 3.8+ required. Found Python {version.major}.{version.minor}")
            return False
    
    def create_virtual_environment(self):
        """Create virtual environment"""
        self.print_header("Creating Virtual Environment")
        
        if self.venv_dir.exists():
            self.print_info("Virtual environment already exists")
            return True
        
        try:
            subprocess.run([sys.executable, '-m', 'venv', str(self.venv_dir)], check=True)
            self.print_success(f"Virtual environment created at {self.venv_dir}")
            return True
        except subprocess.CalledProcessError as e:
            self.print_error(f"Failed to create virtual environment: {e}")
            return False
    
    def get_pip_command(self):
        """Get pip command for current OS"""
        if self.os_type == 'Windows':
            return str(self.venv_dir / 'Scripts' / 'pip.exe')
        else:
            return str(self.venv_dir / 'bin' / 'pip')
    
    def get_python_command(self):
        """Get python command for current OS"""
        if self.os_type == 'Windows':
            return str(self.venv_dir / 'Scripts' / 'python.exe')
        else:
            return str(self.venv_dir / 'bin' / 'python')
    
    def install_dependencies(self):
        """Install required packages"""
        self.print_header("Installing Dependencies")
        
        requirements_file = self.project_dir / 'requirements.txt'
        pip_cmd = self.get_pip_command()
        
        if not requirements_file.exists():
            self.print_error(f"requirements.txt not found at {requirements_file}")
            return False
        
        try:
            self.print_info("Upgrading pip...")
            subprocess.run([pip_cmd, 'install', '--upgrade', 'pip'], check=True)
            
            self.print_info("Installing packages from requirements.txt...")
            subprocess.run([pip_cmd, 'install', '-r', str(requirements_file)], check=True)
            
            self.print_success("All dependencies installed successfully")
            return True
        except subprocess.CalledProcessError as e:
            self.print_error(f"Failed to install dependencies: {e}")
            return False
    
    def verify_installation(self):
        """Verify all packages are installed correctly"""
        self.print_header("Verifying Installation")
        
        packages = ['streamlit', 'pandas', 'numpy', 'plotly', 'scikit-learn', 'requests']
        
        python_cmd = self.get_python_command()
        
        for package in packages:
            try:
                subprocess.run(
                    [python_cmd, '-c', f'import {package.replace("-", "_")}'],
                    check=True,
                    capture_output=True
                )
                self.print_success(f"{package} installed")
            except subprocess.CalledProcessError:
                self.print_error(f"{package} not installed")
                return False
        
        return True
    
    def create_startup_script(self):
        """Create startup scripts for easy launching"""
        self.print_header("Creating Startup Scripts")
        
        if self.os_type == 'Windows':
            script_content = f"""@echo off
cd /d "{self.project_dir}"
call venv\\Scripts\\activate.bat
streamlit run indian_railway_app.py
pause
"""
            script_path = self.project_dir / 'run.bat'
            script_path.write_text(script_content)
            self.print_success(f"Created startup script: run.bat")
        else:
            script_content = f"""#!/bin/bash
cd "{self.project_dir}"
source venv/bin/activate
streamlit run indian_railway_app.py
"""
            script_path = self.project_dir / 'run.sh'
            script_path.write_text(script_content)
            script_path.chmod(0o755)
            self.print_success(f"Created startup script: run.sh")
    
    def create_config_template(self):
        """Create configuration template if needed"""
        self.print_header("Checking Configuration")
        
        config_file = self.project_dir / 'config.py'
        if config_file.exists():
            self.print_success("Configuration file exists")
        else:
            self.print_info("Configuration file will be created automatically")
    
    def print_setup_complete(self):
        """Print setup completion message"""
        self.print_header("Setup Complete! 🎉")
        
        print("Next Steps:")
        print("-" * 60)
        
        if self.os_type == 'Windows':
            print("1. Run the application:")
            print(f"   - Double-click 'run.bat' in {self.project_dir}")
            print(f"   - Or run: streamlit run indian_railway_app.py")
        else:
            print("1. Run the application:")
            print(f"   - Execute: ./run.sh")
            print(f"   - Or run: streamlit run indian_railway_app.py")
        
        print("\n2. The app will open in your browser at http://localhost:8501")
        print("\n3. Features available:")
        print("   ✓ Track Train - Search and track specific trains")
        print("   ✓ Analytics - View route and performance analytics")
        print("   ✓ Signals & Alerts - Monitor signal status")
        print("   ✓ Delay Prediction - AI-powered delay predictions")
        print("   ✓ Statistics - System-wide metrics")
        
        print("\n" + "="*60)
        print("For help, visit: https://github.com/your-repo")
        print("="*60 + "\n")
    
    def run_setup(self):
        """Run complete setup"""
        print("\n" + "="*60)
        print("  Indian Railway App - Setup Wizard")
        print("="*60)
        
        # Check Python version
        if not self.check_python_version():
            self.print_error("Setup failed: Python 3.8+ is required")
            return False
        
        # Create virtual environment
        if not self.create_virtual_environment():
            self.print_error("Setup failed: Could not create virtual environment")
            return False
        
        # Install dependencies
        if not self.install_dependencies():
            self.print_error("Setup failed: Could not install dependencies")
            return False
        
        # Verify installation
        if not self.verify_installation():
            self.print_error("Setup failed: Verification failed")
            return False
        
        # Create startup scripts
        self.create_startup_script()
        
        # Check configuration
        self.create_config_template()
        
        # Print completion message
        self.print_setup_complete()
        
        return True


def main():
    """Main entry point"""
    setup = SetupManager()
    
    try:
        success = setup.run_setup()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n✗ Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error during setup: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
