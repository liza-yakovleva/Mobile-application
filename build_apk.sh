#!/bin/bash
# 🚀 Survey Mobile Pro - APK Build Script
# Run this on Linux or WSL2 to generate Android APK
#
# USAGE: bash build_apk.sh
# TIME: 30-45 minutes for first build
# OUTPUT: bin/surveymobile-1.0.0-debug.apk

set -e

echo "================================"
echo "🔨 Survey Mobile Pro - APK Builder"
echo "================================"
echo ""

# Color codes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check OS
if [[ "$OSTYPE" != "linux-gnu"* ]] && [[ "$OSTYPE" != "msys" ]] && [[ "$OSTYPE" != "cygwin" ]]; then
    echo -e "${RED}❌ This script requires Linux or WSL2${NC}"
    exit 1
fi

# 1. Install Dependencies
echo -e "${YELLOW}📦 Installing dependencies...${NC}"
if command -v apt-get &> /dev/null; then
    sudo apt-get update
    sudo apt-get install -y python3 python3-pip openjdk-17-jdk git
elif command -v yum &> /dev/null; then
    sudo yum install -y python3 java-17-openjdk git
fi

# 2. Install Python packages
echo -e "${YELLOW}🐍 Installing Python packages...${NC}"
pip3 install --upgrade pip
pip3 install buildozer cython==0.29.36

# 3. Set JAVA_HOME
echo -e "${YELLOW}☕ Setting JAVA_HOME...${NC}"
export JAVA_HOME=$(update-alternatives --list java | head -1)
export JAVA_HOME=${JAVA_HOME%/bin/java}
echo "JAVA_HOME=$JAVA_HOME"

# 4. Build APK
echo -e "${YELLOW}🔨 Building APK (this will take 30-45 minutes)...${NC}"
echo ""
buildozer android debug

# 5. Verify
echo ""
if [ -f "bin/surveymobile-1.0.0-debug.apk" ]; then
    echo -e "${GREEN}✅ APK built successfully!${NC}"
    echo -e "${GREEN}📁 Location: bin/surveymobile-1.0.0-debug.apk${NC}"
    ls -lh bin/surveymobile-1.0.0-debug.apk
else
    echo -e "${RED}❌ APK build failed${NC}"
    exit 1
fi

echo ""
echo "================================"
echo "✨ Ready to install on Android device!"
echo "adb install bin/surveymobile-1.0.0-debug.apk"
echo "================================"
