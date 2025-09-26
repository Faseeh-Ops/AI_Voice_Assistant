import os
import subprocess
import sys


def setup_streamlit():
    """Complete setup for Streamlit deployment"""


    print("🚀 Setting up AI/ML Voice Assistant for Streamlit...")

    # Install dependencies
    print("📦 Installing dependencies...")
    dependencies = [
        "streamlit==1.28.2",
        "speechrecognition==3.10.0",
        "pyttsx3==2.90",
        "numpy==1.24.3",
        "pandas==2.0.3"
    ]

    for dep in dependencies:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", dep])
            print(f"✅ {dep} installed")
        except:
            print(f"❌ Failed to install {dep}")

    # Handle PyAudio separately (platform-specific)
    print("\n🔧 Installing PyAudio...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyaudio"])
        print("✅ PyAudio installed")
    except:
        print("⚠️  PyAudio installation failed. Trying platform-specific method...")

        # Platform-specific PyAudio installation
        import platform
        system = platform.system()

        if system == "Windows":
            print("💡 For Windows: Please install PyAudio manually:")
            print("   pip install pipwin")
            print("   pipwin install pyaudio")
        elif system == "Darwin":  # macOS
            print("💡 For macOS: Please install PyAudio manually:")
            print("   brew install portaudio")
            print("   pip install pyaudio")
        else:  # Linux
            print("💡 For Linux: Please install PyAudio manually:")
            print("   sudo apt-get install portaudio19-dev")
            print("   pip install pyaudio")

    print("\n🎉 Setup complete! Run the app with:")
    print("   streamlit run streamlit_app.py")

if __name__ == "__main__":
    setup_streamlit()