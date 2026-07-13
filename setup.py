from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="wifi-signal-tester",
    version="1.0.0",
    author="Ares Research Team",
    author_email="research@ares.local",
    description="WiFi Signal Pattern Analyzer + Deauth Research + Bluetooth Defense + Network Dominion",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/ares-research/wifi-signal-tester",
    packages=find_packages(include=["wifi_signal_tester", "wifi_signal_tester.*"]),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Information Technology",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX :: Linux",
        "Operating System :: Microsoft :: Windows",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: System :: Networking",
        "Topic :: Security",
        "Topic :: Scientific/Engineering",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "full": [
            "pywinrm>=0.5.0",
            "vncdotool>=1.1.0",
            "bluez>=0.2.0",
        ],
        "android": [
            "kivy>=2.1.0",
        ],
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.21.0",
            "black>=23.0.0",
            "mypy>=1.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "wifitester=wifi_signal_tester.__main__:main",
            "ares=wifi_signal_tester.ares.__main__:main",
            "hera=wifi_signal_tester.hera.__main__:main",
            "ares-connect=wifi_signal_tester.ares.connect.__main__:main",
            "ares-dominion=wifi_signal_tester.ares.connect.dominion.__main__:main",
            "ares-ui=wifi_signal_tester.gradio_ui.app:main",
        ],
    ],
    package_data={
        "wifi_signal_tester.ares.connect.dominion": [
            "scenarios/*.yaml",
            "data/*.json",
            "config.yaml",
        ],
        "wifi_signal_tester.hera": [
            "data/*.json",
            "config.yaml",
        ],
        "wifi_signal_tester.gradio_ui": [
            "styles/*.css",
            "assets/*",
        ],
    },
    include_package_data=True,
    zip_safe=False,