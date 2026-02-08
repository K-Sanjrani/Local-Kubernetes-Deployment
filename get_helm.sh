#!/bin/bash

# Script to install Helm if not already present on the system
# This script checks for Helm installation and installs it if missing

echo "Checking if Helm is installed..."

# Check if Helm is already installed
if command -v helm &> /dev/null; then
    echo "✓ Helm is already installed:"
    helm version
    exit 0
else
    echo "✗ Helm is not installed. Installing Helm now..."
    
    # Check if we're on Windows (Git Bash or WSL)
    if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
        echo "Detected Windows environment. Installing Helm using Chocolatey or Scoop..."
        
        # Try installing via Chocolatey first (most common on Windows)
        if command -v choco &> /dev/null; then
            echo "Installing Helm using Chocolatey..."
            choco install kubernetes-helm -y
        elif command -v scoop &> /dev/null; then
            echo "Installing Helm using Scoop..."
            scoop install helm
        else
            echo "Neither Chocolatey nor Scoop is available."
            echo "Downloading Helm binary directly..."
            
            # Download the latest Helm binary for Windows
            HELM_VERSION=$(curl -s https://api.github.com/repos/helm/helm/releases/latest | grep '"tag_name":' | sed -E 's/.*"([^"]+)".*/\1/')
            echo "Latest Helm version: $HELM_VERSION"
            
            # Determine architecture
            if [[ $(uname -m) == "x86_64" ]]; then
                ARCH="amd64"
            else
                ARCH="386"
            fi
            
            # Download Helm
            curl -fsSL -o helm.zip "https://get.helm.sh/helm-$HELM_VERSION-windows-$ARCH.zip"
            
            # Unzip and install
            unzip helm.zip
            cp "windows-$ARCH/helm.exe" /c/Windows/System32/
            
            # Clean up
            rm -rf "windows-$ARCH/" helm.zip
            
            echo "Helm installed successfully!"
        fi
    else
        # For Unix/Linux/macOS systems
        echo "Detected Unix-like environment. Installing Helm using package manager..."
        
        if command -v apt-get &> /dev/null; then
            echo "Installing Helm using apt..."
            curl https://baltocdn.com/helm/signing.asc | gpg --dearmor | sudo tee /usr/share/keyrings/helm.gpg > /dev/null
            apt-get install apt-transport-https --yes
            echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/helm.gpg] https://baltocdn.com/helm/stable/debian/ all main" | sudo tee /etc/apt/sources.list.d/helm-stable-debian.list
            sudo apt-get update
            sudo apt-get install helm
        elif command -v yum &> /dev/null; then
            echo "Installing Helm using yum..."
            cat <<EOF | sudo tee /etc/yum.repos.d/helm-stable.repo
[helm-stable]
name=Helm Stable
baseurl=https://baltocdn.com/helm/stable/\$basearch/
enabled=1
gpgcheck=1
gpgkey=https://baltocdn.com/helm/signing.asc
EOF
            sudo yum install -y helm
        elif command -v brew &> /dev/null; then
            echo "Installing Helm using Homebrew..."
            brew install helm
        else
            echo "Package managers not available. Installing Helm using the official script..."
            curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3
            chmod 700 get_helm.sh
            ./get_helm.sh
            rm get_helm.sh
        fi
    fi
    
    # Verify installation
    if command -v helm &> /dev/null; then
        echo "✓ Helm installed successfully:"
        helm version
    else
        echo "✗ Failed to install Helm. Please install it manually."
        exit 1
    fi
fi